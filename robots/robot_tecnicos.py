"""
Robot TÉCNICOS EN VIVO: captura la ubicación de los técnicos desde Google Maps («Compartir ubicación») y la sube a
Supabase cada 30 s. Con cada subida, la base actualiza el mapa en vivo y guarda el recorrido (ver el README general).

Qué necesita
- Windows con Python 3.10 o más nuevo, y Google Chrome (o Microsoft Edge, que ya viene con Windows).
- Una cuenta Gmail «de rastreo» a la que cada técnico le comparte su ubicación en Google Maps (sin fecha de fin).
- Un archivo .env en esta carpeta (copia .env.ejemplo) con SUPABASE_URL y SUPABASE_SECRET_KEY.
  Si esta carpeta no tiene .env, usa el primero que encuentre subiendo de carpeta.

Cómo funciona
- Tiene su PROPIO navegador (Chrome, o Edge si el PC no tiene Chrome) con un perfil aparte en
  %LOCALAPPDATA%\\RobotTecnicosEnVivo\\perfil. Ahí se inicia sesión UNA vez con la cuenta de rastreo
  (INICIAR SESION GOOGLE.bat).
- Ese navegador corre oculto (sin ventana) y renueva solo la sesión de Google, como cualquier Chrome abierto: por eso
  no hay que exportar cookies a mano ni se vence a las pocas horas.
- Cada 30 s lee «Compartir ubicación» desde la página de Google Maps de ese navegador (la misma consulta que hace la
  librería locationsharinglib) y sube las posiciones a Supabase con la función actualizar_tecnicos.
- Si no hay técnicos compartiendo o una lectura falla, lee cada 60 s. Si Google responde que son demasiadas consultas,
  espera (2, 4, 8 y máximo 10 min) y luego sigue cada 60 s durante 6 horas antes de volver a los 30 s.
- Cada 30 min recarga Google Maps y cada 6 h reabre el navegador. Si el navegador se cae, lo vuelve a abrir; si se cae
  Python, ROBOT TECNICOS EN VIVO.bat lo reinicia.
- Si Google cierra la sesión: lo anota en el mapa (tabla lector_tecnicos), en el log y con una notificación de Windows.
  Sigue revisando cada 5 min hasta que se vuelva a iniciar sesión.
- Si otro PC con el robot leyó bien hace menos de 3 min, los errores de este PC NO se anotan en el mapa (solo en su
  log), para no pisar una lectura buena. Así se pueden tener dos PC de respaldo.
- Mientras corre, no deja que Windows suspenda el PC por inactividad (la pantalla sí puede apagarse).
- La sesión, el candado (un robot por PC) y el estado viven en %LOCALAPPDATA%\\RobotTecnicosEnVivo; el log, en la
  carpeta logs\\ junto a este archivo.

Uso
    python robot_tecnicos.py --automatico         # ROBOT TECNICOS EN VIVO.bat
    python robot_tecnicos.py --iniciar-sesion     # INICIAR SESION GOOGLE.bat
    python robot_tecnicos.py --una [--sin-subir]  # una lectura de prueba
"""
import argparse
import ctypes
import json
import logging
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from logging.handlers import RotatingFileHandler
from pathlib import Path
from urllib.parse import quote, urlencode

try:
    import requests
except ImportError:   # main() la instala
    requests = None

LIBRERIAS = ("playwright", "locationsharinglib", "requests")

# ---------------------------------------------------------------- ajustes
CADA_SEG = 30               # lectura de Google con técnicos compartiendo (no bajar de 30: arriesga la cuenta)
CADA_SEG_LENTO = 60         # sin técnicos, después de una falla o si Google pidió ir más despacio
FRENO_SEG = 120             # Google dice «demasiadas consultas»: primera espera; se dobla si insiste
FRENO_MAX_SEG = 600
FRENO_HORAS = 6             # después de un freno, cuánto sigue al ritmo lento
AUTHUSER = 0                # la cuenta de rastreo es la única del perfil del robot
RECARGAR_MIN = 30           # recarga Google Maps (mantiene viva la sesión)
REABRIR_HORAS = 6           # reabre el navegador entero (evita que crezca la memoria)
SIN_SESION_CADA_SEG = 300   # sin sesión de Google: cada cuánto vuelve a mirar
OTRO_PC_MIN = 3             # si alguien leyó bien hace menos de esto, no anotar errores en el mapa
# -------------------------------------------------------------------------

CARPETA = Path(__file__).resolve().parent
ENV = next((p / ".env" for p in (CARPETA, *CARPETA.parents) if (p / ".env").is_file()), CARPETA / ".env")
LOGS = CARPETA / "logs"
DATOS = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local") / "RobotTecnicosEnVivo"
PERFIL = DATOS / "perfil"              # navegador del robot con la sesión de Google (no borrar)
CANDADO = DATOS / "robot.lock"         # un solo robot automático por PC (aunque haya dos copias)
PAUSA = DATOS / "pausa.flag"           # lo crea --iniciar-sesion para usar el perfil
ESTADO = DATOS / "estado.json"
EQUIPO = os.environ.get("COMPUTERNAME", "este PC")
SIN_VENTANA = getattr(subprocess, "CREATE_NO_WINDOW", 0)

URL_MAPS = f"https://www.google.com/maps?authuser={AUTHUSER}"
URL_LOGIN = "https://accounts.google.com/ServiceLogin?continue=" + quote("https://www.google.com/maps", safe="")
# Misma consulta que hace locationsharinglib (v5.0.3). "pb" solo describe el mapa; no importa.
URL_LECTURA = "https://www.google.com/maps/rpc/locationsharing/read?" + urlencode({
    "authuser": AUTHUSER, "hl": "en", "gl": "us",
    "pb": ("!1m7!8m6!1m3!1i14!2i8413!3i5385!2i6!3x4095"
           "!2m3!1e0!2sm!3i407105169!3m7!2sen!5e1105!12m4"
           "!1e68!2m2!1sset!2sRoadmap!4e1!5m4!1e4!8m2!1e0!"
           "1e1!6m9!1e12!2i2!26m1!4b1!30m1!"
           "1f1.3953487873077393!39b1!44e1!50e0!23i4111425"),
})
# Se ejecuta DENTRO de la página de Google Maps: mismo origen, así la consulta lleva la sesión del navegador.
JS_LEER = """async (url) => {
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), 30000);
  try {
    const r = await fetch(url, {credentials: 'include', cache: 'no-store', signal: ctl.signal});
    return {status: r.status, texto: await r.text()};
  } catch (e) {
    return {status: 0, texto: String(e)};
  } finally { clearTimeout(t); }
}"""
AVISO_SESION = f"sin sesión de Google en el robot ({EQUIPO}): abrir INICIAR SESION GOOGLE.bat"

log = logging.getLogger("tecnicos")


class ErrorRobot(Exception):
    """Problema de configuración: no tiene sentido reintentar (falta .env, no hay navegador...)."""


class ErrorLectura(Exception):
    """La lectura falló pero puede salir bien en el próximo intento (red, Google...)."""


class SinSesion(ErrorLectura):
    """Google no reconoce la sesión de la cuenta de rastreo."""


class GoogleFrena(ErrorLectura):
    """Google responde que son demasiadas consultas: hay que ir más despacio."""


class Ritmo:
    """Cada cuánto leer. Sobrevive a que se reabra el navegador."""

    def __init__(self):
        self.frenos = 0             # frenos seguidos, sin una lectura buena en medio
        self.lento_hasta = 0.0

    def tras_lectura(self, tecnicos):
        self.frenos = 0
        return CADA_SEG if tecnicos and time.monotonic() >= self.lento_hasta else CADA_SEG_LENTO

    def tras_freno(self):
        espera = min(FRENO_SEG * 2 ** min(self.frenos, 8), FRENO_MAX_SEG)
        self.frenos += 1
        self.lento_hasta = time.monotonic() + FRENO_HORAS * 3600
        return espera


RITMO = Ritmo()


# ------------------------------------------------------------- utilidades
def asegurar_librerias():
    """Instala las librerías que falten (solo la primera vez en cada PC). True si quedaron todas."""
    import importlib
    import importlib.util
    import site
    faltan = [m for m in LIBRERIAS if importlib.util.find_spec(m) is None]
    if faltan:
        print(f"Instalando las librerías del robot ({', '.join(faltan)}). Solo pasa la primera vez...")
        subprocess.run([sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
                        "-r", str(CARPETA / "requirements.txt")])
        site.addsitedir(site.getusersitepackages())   # por si pip las dejó en la carpeta del usuario
        importlib.invalidate_caches()
        faltan = [m for m in LIBRERIAS if importlib.util.find_spec(m) is None]
        if faltan:
            print(f"No se pudieron instalar: {', '.join(faltan)}. Revisa el internet y vuelve a abrir el .bat.")
            return False
    global requests
    import requests
    return True


def no_suspender():
    """Mientras el robot corra, Windows no suspende el PC por inactividad (la pantalla sí se apaga)."""
    try:
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)   # CONTINUOUS | SYSTEM_REQUIRED
    except (AttributeError, OSError):
        pass


def configurar_log():
    LOGS.mkdir(exist_ok=True)
    DATOS.mkdir(parents=True, exist_ok=True)
    log.setLevel(logging.INFO)
    archivo = RotatingFileHandler(LOGS / "robot_tecnicos.log", maxBytes=2_000_000, backupCount=3, encoding="utf-8")
    archivo.setFormatter(logging.Formatter("%(asctime)s  %(levelname)-7s %(message)s", "%Y-%m-%d %H:%M:%S"))
    log.addHandler(archivo)
    pantalla = logging.StreamHandler(sys.stdout)
    pantalla.setFormatter(logging.Formatter("%(asctime)s  %(message)s", "%H:%M:%S"))
    log.addHandler(pantalla)


def leer_estado():
    try:
        return json.loads(ESTADO.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def guardar_estado(**cambios):
    estado = {**leer_estado(), **cambios}
    try:
        ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")
    except OSError:
        pass
    return estado


def pid_vivo(pid):
    h = ctypes.windll.kernel32.OpenProcess(0x1000, False, pid)   # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return False
    codigo = ctypes.c_ulong()
    ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(codigo))
    ctypes.windll.kernel32.CloseHandle(h)
    return codigo.value == 259   # STILL_ACTIVE


def pid_del_archivo(ruta):
    try:
        return int(ruta.read_text().strip())
    except (OSError, ValueError):
        return None


def tomar_candado():
    pid = pid_del_archivo(CANDADO)
    if pid and pid != os.getpid() and pid_vivo(pid):
        return False
    CANDADO.write_text(str(os.getpid()))
    return True


def soltar_candado():
    if pid_del_archivo(CANDADO) == os.getpid():
        CANDADO.unlink(missing_ok=True)


def robot_corriendo():
    pid = pid_del_archivo(CANDADO)
    return bool(pid and pid != os.getpid() and pid_vivo(pid))


def pausa_pedida():
    """Hay pausa si existe el archivo y el proceso que la pidió sigue vivo."""
    pid = pid_del_archivo(PAUSA)
    if pid is None:
        return PAUSA.exists()
    if pid_vivo(pid):
        return True
    PAUSA.unlink(missing_ok=True)   # quedó de un --iniciar-sesion que se cerró de golpe
    return False


def dormir(segundos):
    """Espera, pero se despierta antes si piden la pausa. Devuelve True si hay pausa."""
    fin = time.monotonic() + segundos
    while time.monotonic() < fin:
        if pausa_pedida():
            return True
        time.sleep(1)
    return pausa_pedida()


def perfil_en_uso():
    """Chrome/Edge tienen abierto PERFIL\\lockfile mientras usan el perfil; si se puede borrar, está libre."""
    candado = PERFIL / "lockfile"
    if not candado.exists():
        return False
    try:
        candado.unlink()
        return False
    except OSError:
        return True


def cerrar_navegadores_del_perfil():
    """Cierra los navegadores que quedaron abiertos con el perfil del robot (p. ej. si se cerró la
    ventana del robot de golpe). Solo toca los que llevan --user-data-dir=<perfil del robot>."""
    ruta = str(PERFIL).replace("'", "''")
    ps = ("Get-CimInstance Win32_Process -Filter \"name='chrome.exe' or name='msedge.exe'\" | "
          f"Where-Object {{ $_.CommandLine -and $_.CommandLine.Contains('{ruta}') }} | "
          "ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue; $_.ProcessId }")
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                           capture_output=True, text=True, timeout=90, creationflags=SIN_VENTANA)
        cerrados = [l for l in r.stdout.split() if l.isdigit()]
        if cerrados:
            log.info("Se cerraron %d procesos del navegador que habían quedado abiertos", len(cerrados))
            time.sleep(2)
    except (OSError, subprocess.SubprocessError) as e:
        log.warning("No se pudo revisar si quedaron navegadores abiertos: %s", e)


def notificar(titulo, texto):
    """Notificación de Windows (esquina inferior derecha). No abre ventanas ni quita el foco."""
    t1, t2 = (s.replace("'", "''") for s in (titulo, texto))
    ps = (
        "[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null;"
        "$x = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent("
        "[Windows.UI.Notifications.ToastTemplateType]::ToastText02);"
        "$t = $x.GetElementsByTagName('text');"
        f"$t.Item(0).AppendChild($x.CreateTextNode('{t1}')) > $null;"
        f"$t.Item(1).AppendChild($x.CreateTextNode('{t2}')) > $null;"
        "$app = '{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\\WindowsPowerShell\\v1.0\\powershell.exe';"
        "[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($app).Show("
        "[Windows.UI.Notifications.ToastNotification]::new($x))")
    try:
        subprocess.Popen(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=SIN_VENTANA)
    except OSError:
        pass


def buscar_navegador():
    """(canal de Playwright, ruta del .exe). Chrome si está instalado; si no, Edge (viene con Windows).
    Ojo: un perfil creado con uno no sirve con el otro (cada uno cifra sus cookies)."""
    bases = [os.environ.get(k) for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
    for canal, sub in (("chrome", r"Google\Chrome\Application\chrome.exe"),
                       ("msedge", r"Microsoft\Edge\Application\msedge.exe")):
        for base in filter(None, bases):
            exe = Path(base) / sub
            if exe.exists():
                return canal, exe
    raise ErrorRobot("No hay Google Chrome ni Microsoft Edge instalado en este PC")


# --------------------------------------------------------------- Supabase
def supabase():
    """(url, encabezados) con la clave SECRETA del .env (service_role): solo vive en el PC del robot."""
    pares = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8").splitlines():
            if "=" in linea and not linea.lstrip().startswith("#"):
                k, v = linea.split("=", 1)
                pares[k.strip()] = v.strip().strip('"')
    url, clave = pares.get("SUPABASE_URL"), pares.get("SUPABASE_SECRET_KEY")
    if not url or not clave:
        raise ErrorRobot(f"Falta SUPABASE_URL o SUPABASE_SECRET_KEY en {ENV} (copia .env.ejemplo como .env y llénalo)")
    h = {"apikey": clave, "Content-Type": "application/json", "User-Agent": "robot-tecnicos-en-vivo"}
    if clave.startswith("eyJ"):   # clave service_role antigua (JWT)
        h["Authorization"] = f"Bearer {clave}"
    return url.rstrip("/"), h


def subir(filas, error=None):
    """Función actualizar_tecnicos de la base. filas=None conserva las posiciones anteriores (solo anota el error)."""
    url, h = supabase()
    cuerpo = json.dumps({"p_filas": filas, "p_error": error}, ensure_ascii=False).encode("utf-8")
    r = requests.post(f"{url}/rest/v1/rpc/actualizar_tecnicos", data=cuerpo, headers=h, timeout=30)
    r.raise_for_status()
    return r.json()


def anotar_error(texto):
    """Anota el error en el mapa, salvo que alguien (quizá otro PC) haya leído bien hace poco."""
    try:
        url, h = supabase()
        r = requests.get(f"{url}/rest/v1/lector_tecnicos?select=leido&id=eq.1", headers=h, timeout=20)
        r.raise_for_status()
        leido = (r.json() or [{}])[0].get("leido")
        try:
            hace = datetime.now(timezone.utc) - datetime.fromisoformat(leido) if leido else None
        except ValueError:
            hace = None
        if hace is not None and hace < timedelta(minutes=OTRO_PC_MIN):
            log.info("   (no se anota en el mapa: hubo una lectura buena hace %d s)", hace.total_seconds())
            return
        subir(None, texto)
    except requests.RequestException as e:
        log.warning("   No se pudo anotar el error en Supabase: %s", e)


# ------------------------------------------------------------- navegador
def interpretar(texto):
    """Respuesta de Google -> filas para actualizar_tecnicos."""
    from locationsharinglib.locationsharinglib import Person
    from locationsharinglib.locationsharinglibexceptions import InvalidData

    try:
        datos = json.loads(texto.split("'", 1)[1])
    except (ValueError, IndexError):
        raise ErrorLectura("Google devolvió algo que no se pudo leer (¿cambió el formato?)") from None
    if len(datos) > 6 and datos[6] == "GgA=":
        raise SinSesion(AVISO_SESION)

    filas = []
    for info in datos[0] or []:
        try:
            p = Person(info)
        except InvalidData:
            continue  # comparte, pero Google no tiene su posición ahora
        if p.latitude is None or p.longitude is None or not p.timestamp:
            continue
        filas.append({
            "id": str(p.id), "nombre": p.full_name or p.nickname or "Sin nombre", "foto": p.picture_url,
            "lat": p.latitude, "lon": p.longitude,
            "fecha": datetime.fromtimestamp(p.timestamp / 1000, timezone.utc).isoformat(timespec="seconds"),
            "precision_m": p.accuracy, "direccion": p.address,
            "bateria": p.battery_level, "cargando": bool(p.charging),
        })
    return filas


class Navegador:
    """Chrome/Edge oculto con el perfil del robot y una pestaña en Google Maps."""

    def __init__(self, canal):
        self.canal = canal
        self.pw = self.ctx = self.page = None
        self.abierto = self.recargado = 0.0

    def __enter__(self):
        from playwright.sync_api import sync_playwright
        PERFIL.mkdir(parents=True, exist_ok=True)
        self.pw = sync_playwright().start()
        try:
            self.ctx = self._lanzar(None)
            ua = self.ctx.pages[0].evaluate("navigator.userAgent") if self.ctx.pages else ""
            if "Headless" in ua:   # que Google vea un Chrome normal
                self.ctx.close()
                self.ctx = self._lanzar(ua.replace("HeadlessChrome", "Chrome").replace("Headless", ""))
            self.page = self.ctx.pages[0] if self.ctx.pages else self.ctx.new_page()
            self.abierto = time.monotonic()
            self.recargar()
        except BaseException:
            self.__exit__(None, None, None)
            raise
        return self

    def _lanzar(self, ua):
        return self.pw.chromium.launch_persistent_context(
            str(PERFIL), channel=self.canal, headless=True, user_agent=ua,
            viewport={"width": 1280, "height": 800},
            args=["--no-first-run", "--no-default-browser-check", "--disable-blink-features=AutomationControlled"],
            ignore_default_args=["--enable-automation"])

    def __exit__(self, *_):
        for cerrar in (getattr(self.ctx, "close", None), getattr(self.pw, "stop", None)):
            try:
                if cerrar:
                    cerrar()
            except Exception:
                pass
        self.pw = self.ctx = self.page = None

    def recargar(self):
        self.page.goto(URL_MAPS, wait_until="domcontentloaded", timeout=90_000)
        self.recargado = time.monotonic()

    def hay_cookies_de_sesion(self):
        nombres = {c["name"] for c in self.ctx.cookies("https://www.google.com")}
        return bool(nombres & {"SID", "__Secure-1PSID", "__Secure-3PSID"})

    def leer(self):
        """Una lectura de "Compartir ubicación" desde la página de Maps (mismo origen: lleva la sesión)."""
        from playwright.sync_api import Error as ErrorPlaywright
        if not self.page.url.startswith("https://www.google.com/"):
            self.recargar()
            if not self.page.url.startswith("https://www.google.com/"):
                raise ErrorLectura(f"Google Maps no abrió (quedó en {self.page.url[:60]})")
        try:
            r = self.page.evaluate(JS_LEER, URL_LECTURA)
        except ErrorPlaywright:
            self.recargar()   # la página estaba navegando o se colgó; si vuelve a fallar, se reabre todo
            r = self.page.evaluate(JS_LEER, URL_LECTURA)
        if r["status"] == 0:
            raise ErrorLectura(f"Sin conexión con Google ({r['texto'][:80]})")
        if r["status"] in (401, 403) and not self.hay_cookies_de_sesion():
            raise SinSesion(AVISO_SESION)
        if r["status"] == 429:
            raise GoogleFrena("Error 429: Google pide consultar menos seguido")
        if r["status"] != 200:
            raise ErrorLectura(f"Google respondió {r['status']}")
        if not self.hay_cookies_de_sesion():
            raise SinSesion(AVISO_SESION)
        return interpretar(r["texto"])


# ------------------------------------------------------------------ modos
def resumen(filas):
    return f"{len(filas)} técnicos con ubicación"


def automatico(sin_subir):
    if not tomar_candado():
        log.error("Ya hay un robot de técnicos corriendo en este PC (candado: %s)", CANDADO)
        return 2
    try:
        canal, exe = buscar_navegador()
        if not sin_subir:
            supabase()   # falla aquí mismo si falta el .env
        log.info("Robot TÉCNICOS EN VIVO en %s. Lee Google Maps cada %d s (%d s sin técnicos) y sube al mapa.",
                 EQUIPO, CADA_SEG, CADA_SEG_LENTO)
        log.info("Navegador: %s (oculto). Perfil: %s", exe.name, PERFIL)
        log.info("Para detenerlo, cierra esta ventana.%s", "  [PRUEBA: no sube nada]" if sin_subir else "")
        no_suspender()
        cerrar_navegadores_del_perfil()
        fallos = 0
        while True:
            if pausa_pedida():
                log.info("Pausa: alguien está iniciando sesión de Google con el perfil del robot. Espero...")
                while pausa_pedida():
                    time.sleep(2)
                log.info("Fin de la pausa: sigo leyendo.")
            try:
                with Navegador(canal) as nav:
                    fallos = 0
                    trabajar(nav, sin_subir)
            except ErrorRobot:
                raise
            except Exception as e:
                fallos += 1
                log.warning("El navegador falló (%s: %s). Se reabre en %d s.",
                            type(e).__name__, str(e).splitlines()[0][:160], min(30 * fallos, 300))
                cerrar_navegadores_del_perfil()
                dormir(min(30 * fallos, 300))
    except ErrorRobot as e:
        log.error("%s", e)
        return 3
    finally:
        soltar_candado()


def trabajar(nav, sin_subir):
    """Lee y sube hasta que toque reabrir el navegador o pidan la pausa."""
    estado = leer_estado()
    while time.monotonic() - nav.abierto < REABRIR_HORAS * 3600:
        if time.monotonic() - nav.recargado > RECARGAR_MIN * 60:
            nav.recargar()
        try:
            try:
                filas = nav.leer()
            except SinSesion:
                nav.recargar()   # a veces solo faltaba renovar la sesión: un intento más
                filas = nav.leer()
        except SinSesion as e:
            if estado.get("sesion_ok"):
                log.error("*** GOOGLE CERRÓ LA SESIÓN DE LA CUENTA DE RASTREO ***")
                notificar("Robot técnicos en vivo: sin sesión de Google",
                          "Abre INICIAR SESION GOOGLE.bat (carpeta del robot) y entra con la cuenta de rastreo.")
                estado = guardar_estado(sesion_ok=False, sesion_perdida=datetime.now().isoformat(timespec="seconds"))
            log.warning("Sin sesión de Google. Abre INICIAR SESION GOOGLE.bat y entra con la cuenta de rastreo. "
                        "Vuelvo a mirar en %d min.", SIN_SESION_CADA_SEG // 60)
            if not sin_subir:
                anotar_error(str(e))
            if dormir(SIN_SESION_CADA_SEG):
                return
            continue
        except ErrorLectura as e:
            espera = RITMO.tras_freno() if isinstance(e, GoogleFrena) else CADA_SEG_LENTO
            log.warning("ERROR: %s. Vuelvo a leer en %d s.", e, espera)
            if not sin_subir:
                anotar_error(str(e))
            if dormir(espera):
                return
            continue

        if not estado.get("sesion_ok"):
            log.info("Sesión de Google OK.")
            estado = guardar_estado(sesion_ok=True)
        if sin_subir:
            log.info("%s (prueba: no se sube)", resumen(filas))
        else:
            try:
                subir(filas)
                log.info("%s · subido", resumen(filas))
                guardar_estado(ultima_subida=datetime.now().isoformat(timespec="seconds"))
            except requests.RequestException as e:
                detalle = e.response.text[:200] if getattr(e, "response", None) is not None else ""
                log.warning("ERROR al subir a Supabase: %s %s", e, detalle)
        if dormir(RITMO.tras_lectura(len(filas))):
            return
    log.info("Reabro el navegador (cada %d h, para que no crezca la memoria).", REABRIR_HORAS)


def una(sin_subir):
    if robot_corriendo():
        log.error("El robot automático está corriendo y usa el navegador; ciérralo para probar una lectura.")
        return 2
    canal, _ = buscar_navegador()
    cerrar_navegadores_del_perfil()
    try:
        with Navegador(canal) as nav:
            filas = nav.leer()
    except ErrorLectura as e:
        log.error("ERROR: %s", e)
        return 1
    log.info("%s%s", resumen(filas), " (prueba: no se sube)" if sin_subir else "")
    for f in filas:
        log.info("   %s · %s · %.5f, %.5f · batería %s", f["nombre"], f["fecha"], f["lat"], f["lon"], f["bateria"])
    if not sin_subir:
        subir(filas)
        log.info("Subido a Supabase.")
    guardar_estado(sesion_ok=True)
    return 0


def iniciar_sesion():
    canal, exe = buscar_navegador()
    PERFIL.mkdir(parents=True, exist_ok=True)
    PAUSA.write_text(str(os.getpid()))
    try:
        if robot_corriendo():
            print("El robot está corriendo: le pido que suelte el navegador un momento...")
        limite = time.monotonic() + 40
        while perfil_en_uso() and time.monotonic() < limite:
            time.sleep(1)
        if perfil_en_uso():
            if robot_corriendo():
                print("\nEl robot no soltó el navegador. Cierra la ventana del robot y vuelve a abrir este .bat.")
                return 1
            cerrar_navegadores_del_perfil()

        print()
        print("  Se abre una ventana de %s SOLO para el robot (no es tu navegador de siempre)." % (
            "Google Chrome" if canal == "chrome" else "Microsoft Edge"))
        print("  1) Entra con la CUENTA GMAIL DE RASTREO (la que ve la ubicación de los técnicos).")
        print("  2) Espera a que abra Google Maps. Si pregunta, marca que confíe en este dispositivo.")
        print("  3) CIERRA esa ventana. El robot comprueba la sesión y sigue solo.")
        print()
        proceso = subprocess.Popen([str(exe), f"--user-data-dir={PERFIL}", "--no-first-run",
                                    "--no-default-browser-check", "--new-window", URL_LOGIN])
        proceso.wait()
        limite = time.monotonic() + 30
        while perfil_en_uso() and time.monotonic() < limite:
            time.sleep(1)

        print("Ventana cerrada. Compruebo la sesión...")
        try:
            with Navegador(canal) as nav:
                filas = nav.leer()
        except SinSesion:
            print("\n*** Google todavía no reconoce la sesión. Vuelve a abrir este .bat y entra con la cuenta.")
            return 1
        except ErrorLectura as e:
            print(f"\n*** No se pudo comprobar: {e}")
            return 1
        guardar_estado(sesion_ok=True, sesion_iniciada=datetime.now().isoformat(timespec="seconds"))
        print(f"\nSESIÓN OK: {resumen(filas)}.")
        if robot_corriendo():
            print("El robot sigue solo en su ventana.")
        else:
            print("Ahora abre ROBOT TECNICOS EN VIVO.bat para que quede corriendo.")
        return 0
    finally:
        PAUSA.unlink(missing_ok=True)


def main():
    ap = argparse.ArgumentParser(description="Robot que sube al mapa la ubicación de los técnicos (Google Maps).")
    modo = ap.add_mutually_exclusive_group(required=True)
    modo.add_argument("--automatico", action="store_true", help="lee y sube cada 30 s sin parar")
    modo.add_argument("--iniciar-sesion", action="store_true", help="abre el navegador del robot para entrar a Google")
    modo.add_argument("--una", action="store_true", help="una sola lectura de prueba")
    ap.add_argument("--sin-subir", action="store_true", help="no sube nada a Supabase (pruebas)")
    args = ap.parse_args()
    if not asegurar_librerias():
        return 3
    configurar_log()
    try:
        if args.iniciar_sesion:
            return iniciar_sesion()
        if args.una:
            return una(args.sin_subir)
        return automatico(args.sin_subir)
    except ErrorRobot as e:
        log.error("%s", e)
        return 3


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nDetenido.")
        sys.exit(0)
