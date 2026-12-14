# -*- coding: utf-8 -*-
"""
CENTRAL DE ROBOTS · CIC
Panel de consola para ver y manejar todos los robots desde un solo lugar.

  - Arranca los robots, los vuelve a levantar si se caen y lleva su registro.
  - Teclas: 1-5 elegir · E ejecutar ahora · P pausar/reanudar · R reiniciar · H horario
            G sesión Google · V ver registro · A abrir app · Q salir
  - Los robots se configuran en robots.json (misma carpeta).
  - Control desde el celular: la Central avisa su estado a Supabase cada 20 s y recibe órdenes
    (encender, pausar, leer ahora, reiniciar, horario) desde la pestaña Control de la app.
  - Despertar solo: deja el PC sin suspensión mientras está enchufado y crea la tarea de Windows
    "CIC Despertar robots" (5:45 a. m.), que despierta el PC y abre la Central si estaba cerrada.

Se abre con "CENTRAL DE ROBOTS.bat".
"""
import os, sys, re, json, time, threading, subprocess, collections, datetime as dt, webbrowser, math, socket, hashlib, urllib.request

CARPETA = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(CARPETA, "robots.json")
ESTADO = os.path.join(CARPETA, "central_estado.json")
LOGDIR = os.path.join(CARPETA, "logs")
LOGF = os.path.join(LOGDIR, "central.log")
CANDADO = os.path.join(CARPETA, "central.lock")
ES_WIN = os.name == "nt"
SIN_VENTANA = getattr(subprocess, "CREATE_NO_WINDOW", 0)
VENTANA_NUEVA = getattr(subprocess, "CREATE_NEW_CONSOLE", 0)
REINTENTO_SEG = 30          # si un robot continuo se cae, se vuelve a abrir a los 30 s
MAX_ROBOTS = 5
VERSION = "2026.12.14-2"
ACTUALIZAR_URL = "https://ciconstructores.github.io/robots/"   # aquí se publican las versiones nuevas
REVISAR_ACTUALIZACION_SEG = 120                                  # cada 2 min mira si hay versión nueva
REINICIAR_CODIGO = 5                                             # el .bat vuelve a abrir la Central con este código
REMOTO_SEG = 20                                                  # cada 20 s: estado a Supabase y órdenes del celular
HORA_DESPERTAR = "05:45"                                         # Windows despierta el PC a esta hora
TAREA_DESPERTAR = "CIC Despertar robots"
DESPERTAR_VER = 1                                                # súbelo para volver a aplicar la configuración


# ---------------------------------------------------------------- librerías
def asegurar_rich():
    try:
        import rich  # noqa
    except ImportError:
        print("Instalando la librería del panel (rich). Solo pasa la primera vez...")
        subprocess.run([sys.executable, "-m", "pip", "install", "--disable-pip-version-check", "-q", "rich>=13"], check=False)


asegurar_rich()
from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.layout import Layout
from rich.progress_bar import ProgressBar
from rich.live import Live
from rich import box

# ---------------------------------------------------------------- colores
AZ = "#2EE6A6"; AZ2 = "#0B7A4B"; AZ3 = "#14523C"; NAV = "#0A1F18"; BG = "#07120E"
VER = "#2ECC71"; AMB = "#F2B705"; ROJ = "#E5484D"; GR = "#8A9BA8"; TXT = "#E6EDF3"; LIN = "#1E3A30"; APAG = "#34483F"


# Emblema CIC en pixeles, se dibuja al tamaño que quepa: . vacío · g verde · G borde · w ranura · f llama
def crear_emblema(ancho):
    W = max(10, ancho)                    # ancho del cuadro en pixeles (1 pixel = 1 columna)
    H = round(W * 1.05)                   # alto del cuadro
    L = max(6, round(W * 0.42))           # alto de la llama
    tot = [["."] * (W + 2) for _ in range(H + L)]
    r = max(2, W // 7)                    # radio de las esquinas
    for y in range(H):
        for x in range(W):
            dx = max(0, r - x, x - (W - 1 - r)); dy = max(0, r - y, y - (H - 1 - r))
            if dx * dx + dy * dy <= r * r + 1:
                borde = x >= W - 2 or y >= H - 2
                tot[L + y][x + 1] = "G" if borde else "g"
    sx = round(W * 0.40); sw = max(2, round(W * 0.11))          # ranura vertical
    for y in range(round(H * 0.12), round(H * 0.86)):
        for x in range(sx, sx + sw): tot[L + y][x + 1] = "w"
    gy = round(H * 0.42); gh = max(2, round(H * 0.09))          # ranura horizontal hacia la derecha
    for y in range(gy, gy + gh):
        for x in range(sx, W + 1): tot[L + y][x + 1] = "w"
    cxf = W * 0.74                                               # llama: hoja curva que sube desde la esquina
    for y in range(L):
        t = y / max(1, L - 1)                                    # 0 arriba, 1 abajo
        half = max(0.5, W * 0.16 * t ** 0.75)
        c = cxf - W * 0.10 * (1 - t) ** 1.6
        for x in range(W + 2):
            if abs(x - c) <= half: tot[y][x] = "f"
    filas = ["".join(f) for f in tot]
    if len(filas) % 2: filas.append("." * (W + 2))
    return filas


ESTADOS = {  # clave: (color, texto, ojos, boca)
    "trabajando":   (VER, "● trabajando", "◉ ◉", " ◡ "),
    "ejecutando":   (VER, "● ejecutando", "◉ ◉", " ◡ "),
    "esperando":    ("#4CC3FF",  "● esperando", "▪ ▪", " ─ "),
    "iniciando":    ("#4CC3FF",  "● iniciando", "▪ ▪", " ○ "),
    "con alerta":   (AMB, "▲ con alerta", "▲ ▲", " ~ "),
    "detenido":     (ROJ, "■ detenido", "x x", " ︵"),
    "pausado":      (GR,  "Ⅱ pausado", "- -", " ─ "),
    "fuera de horario": (GR, "◐ fuera de horario", "- -", " ─ "),
    "sin configurar": (APAG, "○ sin configurar", "· ·", "   "),
}

RE_FALLA = re.compile(r"error|fall[oó]|no se pudo|sin sesi[oó]n|\*\*\*|traceback|exception", re.I)


def ahora():
    return dt.datetime.now()


def hhmmss(t):
    return t.strftime("%H:%M:%S") if t else "—"


def hhmm(t):
    return t.strftime("%H:%M") if t else "—"


def duracion(seg):
    seg = int(max(0, seg)); h, m = seg // 3600, seg % 3600 // 60
    return f"{h} h {m:02d} min" if h else f"{m} min"


def escribir_log(linea):
    try:
        os.makedirs(LOGDIR, exist_ok=True)
        with open(LOGF, "a", encoding="utf-8") as f:
            f.write(f"{ahora():%Y-%m-%d %H:%M:%S}  {linea}\n")
    except OSError:
        pass


# ---------------------------------------------------------------- un solo panel por PC
def pid_vivo(pid):
    if not pid:
        return False
    if ES_WIN:
        import ctypes
        h = ctypes.windll.kernel32.OpenProcess(0x1000, False, int(pid))
        if not h:
            return False
        code = ctypes.c_ulong()
        ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(code))
        ctypes.windll.kernel32.CloseHandle(h)
        return code.value == 259
    try:
        os.kill(int(pid), 0); return True
    except OSError:
        return False


def tomar_candado():
    try:
        with open(CANDADO) as f:
            if pid_vivo(int(f.read().strip() or 0)):
                return False
    except (OSError, ValueError):
        pass
    with open(CANDADO, "w") as f:
        f.write(str(os.getpid()))
    return True


# ---------------------------------------------------------------- los robots mueren con la Central
_JOB = None


def trabajo_windows():
    """Crea un 'Job' de Windows: si la ventana de la Central se cierra, Windows cierra también sus robots."""
    global _JOB
    if not ES_WIN or _JOB is not None:
        return _JOB
    try:
        import ctypes
        from ctypes import wintypes
        k32 = ctypes.windll.kernel32

        class IO(ctypes.Structure):
            _fields_ = [(n, ctypes.c_ulonglong) for n in ("a", "b", "c", "d", "e", "f")]

        class BASIC(ctypes.Structure):
            _fields_ = [("PerProcessUserTimeLimit", ctypes.c_longlong), ("PerJobUserTimeLimit", ctypes.c_longlong),
                        ("LimitFlags", wintypes.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                        ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
                        ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD), ("SchedulingClass", wintypes.DWORD)]

        class EXT(ctypes.Structure):
            _fields_ = [("Basic", BASIC), ("Io", IO), ("ProcessMemoryLimit", ctypes.c_size_t),
                        ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcessMemoryUsed", ctypes.c_size_t),
                        ("PeakJobMemoryUsed", ctypes.c_size_t)]

        k32.CreateJobObjectW.restype = wintypes.HANDLE
        job = k32.CreateJobObjectW(None, None)
        info = EXT(); info.Basic.LimitFlags = 0x2000          # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        k32.SetInformationJobObject(wintypes.HANDLE(job), 9, ctypes.byref(info), ctypes.sizeof(info))
        _JOB = job
    except Exception:
        _JOB = 0
    return _JOB


def meter_en_trabajo(pid):
    job = trabajo_windows()
    if not job:
        return
    try:
        import ctypes
        from ctypes import wintypes
        k32 = ctypes.windll.kernel32
        k32.OpenProcess.restype = wintypes.HANDLE
        h = k32.OpenProcess(0x1F0FFF, False, int(pid))
        if h:
            k32.AssignProcessToJobObject(wintypes.HANDLE(job), wintypes.HANDLE(h)); k32.CloseHandle(wintypes.HANDLE(h))
    except Exception:
        pass


def matar_pid(pid):
    if ES_WIN:
        subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True, creationflags=SIN_VENTANA)
    else:
        try: os.kill(int(pid), 15)
        except OSError: pass


# ---------------------------------------------------------------- python para los robots
def python_exe():
    exe = sys.executable
    if exe.lower().endswith("pythonw.exe"):
        exe = exe[:-5] + ".exe"
    return exe


# ---------------------------------------------------------------- teclado (Windows)
def teclado_windows():
    """Lee SOLO teclas pulsadas de verdad. Windows Terminal mete en la entrada señales internas
    (foco, tamaño, respuestas) como si fueran teclas con código virtual 0: esas se descartan."""
    import ctypes
    from ctypes import wintypes
    k32 = ctypes.windll.kernel32

    class KEY(ctypes.Structure):
        _fields_ = [("bKeyDown", wintypes.BOOL), ("wRepeatCount", wintypes.WORD), ("wVirtualKeyCode", wintypes.WORD),
                    ("wVirtualScanCode", wintypes.WORD), ("uChar", wintypes.WCHAR), ("dwControlKeyState", wintypes.DWORD)]

    class EV(ctypes.Union):
        _fields_ = [("KeyEvent", KEY), ("pad", ctypes.c_byte * 16)]

    class REC(ctypes.Structure):
        _fields_ = [("EventType", wintypes.WORD), ("Event", EV)]

    h = k32.GetStdHandle(-10)
    rec = REC(); n = wintypes.DWORD(); leidos = wintypes.DWORD()

    def leer():
        while True:
            if not k32.GetNumberOfConsoleInputEvents(h, ctypes.byref(n)) or n.value == 0:
                return None
            if not k32.ReadConsoleInputW(h, ctypes.byref(rec), 1, ctypes.byref(leidos)):
                return None
            if rec.EventType != 1:
                continue
            ke = rec.Event.KeyEvent
            if not ke.bKeyDown or ke.wVirtualKeyCode == 0 or not ke.uChar:
                continue                       # no es una tecla real
            return ke.uChar

    try:
        leer()  # prueba
        return leer
    except Exception:
        import msvcrt
        return lambda: msvcrt.getwch() if msvcrt.kbhit() else None


# ---------------------------------------------------------------- configuración
CONFIG_INICIAL = {
    "app": "https://ciconstructores.github.io/ubicacion/",
    "robots": [
        {
            "id": "ubicacion",
            "nombre": "UBICACIÓN TÉCNICOS",
            "descripcion": "Lee Google Maps y sube a Supabase",
            "tipo": "continuo",
            "carpeta": ".",
            "comando": ["robot_tecnicos.py", "--automatico"],
            "sesion_google": ["robot_tecnicos.py", "--iniciar-sesion"],
            "cada_seg": 60,
            "texto_ok": "subido",
            "horario": "siempre",
            "conexiones": ["Google", "Supabase"],
            "candado": "%LOCALAPPDATA%/RobotTecnicosEnVivo/robot.lock",
        },
        {"id": "libre2", "nombre": "ROBOT 2", "tipo": "libre"},
        {"id": "libre3", "nombre": "ROBOT 3", "tipo": "libre"},
        {"id": "libre4", "nombre": "ROBOT 4", "tipo": "libre"},
        {"id": "libre5", "nombre": "ROBOT 5", "tipo": "libre"},
    ],
}


def leer_config():
    if not os.path.exists(CONFIG):
        guardar_config(CONFIG_INICIAL)
    with open(CONFIG, encoding="utf-8") as f:
        c = json.load(f)
    rob = c.get("robots", [])[:MAX_ROBOTS]
    while len(rob) < MAX_ROBOTS:
        rob.append({"id": f"libre{len(rob)+1}", "nombre": f"ROBOT {len(rob)+1}", "tipo": "libre"})
    c["robots"] = rob
    return c


def guardar_config(c):
    with open(CONFIG, "w", encoding="utf-8") as f:
        json.dump(c, f, ensure_ascii=False, indent=2)


DIAS_PAL = {"lunes": "L", "martes": "M", "miercoles": "X", "miércoles": "X", "jueves": "J", "viernes": "V",
            "sabado": "S", "sábado": "S", "domingo": "D"}


def normalizar_horario(txt):
    """Convierte lo que escriba la persona a 'siempre' o 'L-S 06:00-19:00'. Devuelve None si no se entiende."""
    t = " ".join(txt.lower().replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u").split())
    if not t:
        return None
    horas = re.findall(r"(\d{1,2})(?::(\d{2}))?\s*(am|pm|a\.?\s*m\.?|p\.?\s*m\.?)?", t)
    if t in ("siempre", "todo", "todos los dias", "todos los dias todo el dia", "24 horas", "24/7", "domingo a domingo",
             "lunes a domingo", "todo el dia", "toda la semana") or (("domingo a domingo" in t or "lunes a domingo" in t
                                                                     or "todos los dias" in t) and not re.search(r"\d", t)):
        return "siempre"
    m = re.match(r"\s*([lmxjvsd](?:-[lmxjvsd])?(?:,[lmxjvsd](?:-[lmxjvsd])?)*)?\s*(\d{1,2}:\d{2})\s*-\s*(\d{1,2}:\d{2})\s*$", t)
    if m:
        d = (m.group(1) or "").upper()
        return (d + " " if d else "") + f"{int(m.group(2).split(':')[0]):02d}:{m.group(2).split(':')[1]}-{int(m.group(3).split(':')[0]):02d}:{m.group(3).split(':')[1]}"
    # frases: "lunes a sabado de 6 a 19", "domingo a domingo 6:00 a 18:00"
    dias = ""
    md = re.search(r"(lunes|martes|miercoles|jueves|viernes|sabado|domingo)\s+a\s+(lunes|martes|miercoles|jueves|viernes|sabado|domingo)", t)
    if md:
        a, b = DIAS_PAL[md.group(1)], DIAS_PAL[md.group(2)]
        dias = "" if (a, b) in (("D", "D"), ("L", "D")) else f"{a}-{b}"
    hs = []
    for h, mi, ap in re.findall(r"\b(\d{1,2})(?::(\d{2}))?\s*(am|pm|a\.\s*m\.|p\.\s*m\.)?", t):
        hh = int(h); ap = (ap or "").replace(".", "").replace(" ", "")
        if ap == "pm" and hh < 12: hh += 12
        if ap == "am" and hh == 12: hh = 0
        if 0 <= hh <= 24: hs.append(f"{hh:02d}:{mi or '00'}")
    if len(hs) >= 2:
        return (dias + " " if dias else "") + f"{hs[0]}-{hs[1]}"
    if md and not hs:
        return "siempre" if not dias else f"{dias} 00:00-24:00"
    return None


def en_horario(h, t=None):
    """horario: 'siempre' o 'L-S 06:00-19:00' (días L M X J V S D, rango o lista)."""
    if not h or h == "siempre":
        return True
    t = t or ahora()
    m = re.match(r"\s*([LMXJVSD,\-]+)?\s*(\d{1,2}:\d{2})\s*-\s*(\d{1,2}:\d{2})", h, re.I)
    if not m:
        return True
    dias_txt, d, a = m.groups()
    letras = "LMXJVSD"
    if dias_txt:
        dias = set()
        for parte in dias_txt.upper().split(","):
            if "-" in parte and len(parte) == 3:
                i, j = letras.index(parte[0]), letras.index(parte[2]); dias |= set(range(i, j + 1))
            else:
                dias |= {letras.index(x) for x in parte if x in letras}
        if t.weekday() not in dias:
            return False
    hm = t.hour * 60 + t.minute
    a1 = int(d.split(":")[0]) * 60 + int(d.split(":")[1]); a2 = int(a.split(":")[0]) * 60 + int(a.split(":")[1])
    if a2 <= a1: a2 = 24 * 60
    return a1 <= hm < a2


# ---------------------------------------------------------------- un robot
class Robot:
    def __init__(self, cfg, central):
        self.cfg = cfg; self.central = central
        self.proc = None; self.lineas = collections.deque(maxlen=400)
        self.pausado = False; self.ultima = None; self.ultima_ok = None; self.ultimo_msg = ""
        self.alerta = ""; self.desde = None; self.reinicio_en = None; self.reinicios = 0
        self.ok_hoy = 0; self.fallos_hoy = 0; self.horas_ok = [0] * 24; self.horas_falla = [0] * 24
        self.dia = ahora().date(); self.ejecutando_desde = None; self.proxima_prog = None
        self.forzado = None      # fecha: encendido desde el celular fuera de horario (vale solo ese día)
        self.lock = threading.Lock()

    # --- datos de configuración
    @property
    def libre(self): return self.cfg.get("tipo") == "libre"
    @property
    def continuo(self): return self.cfg.get("tipo") == "continuo"
    @property
    def nombre(self): return self.cfg.get("nombre", "ROBOT")

    def carpeta(self):
        return os.path.normpath(os.path.join(CARPETA, self.cfg.get("carpeta", ".")))

    # --- estado
    def estado(self):
        if self.libre: return "sin configurar"
        if self.pausado: return "pausado"
        if not self.dentro() and not self.vivo(): return "fuera de horario"
        if self.continuo:
            if not self.vivo():
                return "detenido" if self.reinicio_en or self.desde else "iniciando"
            if self.alerta: return "con alerta"
            if not self.ultima_ok: return "iniciando"
            if (ahora() - self.ultima_ok).total_seconds() > 3 * self.cfg.get("cada_seg", 60) + 30: return "con alerta"
            return "trabajando"
        if self.vivo(): return "ejecutando"
        return "con alerta" if self.alerta else "esperando"

    def vivo(self):
        return self.proc is not None and self.proc.poll() is None

    def dentro(self):
        return en_horario(self.cfg.get("horario")) or self.forzado == ahora().date()

    def proxima(self):
        if self.libre or self.pausado: return None
        if self.continuo:
            base = self.ultima_ok or self.desde
            return base + dt.timedelta(seconds=self.cfg.get("cada_seg", 60)) if base else None
        return self.proxima_prog

    def calcular_proxima_prog(self):
        t = ahora()
        if self.cfg.get("cada_min"):
            base = self.ultima or t
            self.proxima_prog = base + dt.timedelta(minutes=int(self.cfg["cada_min"]))
            if self.proxima_prog < t: self.proxima_prog = t
            return
        cands = []
        for h in self.cfg.get("horas", []):
            try:
                hh, mm = map(int, h.split(":"))
            except ValueError:
                continue
            c = t.replace(hour=hh, minute=mm, second=0, microsecond=0)
            if c <= t: c += dt.timedelta(days=1)
            cands.append(c)
        self.proxima_prog = min(cands) if cands else None

    # --- registro
    def anotar(self, msg, tipo=None):
        t = ahora()
        if t.date() != self.dia:
            self.dia = t.date(); self.ok_hoy = self.fallos_hoy = 0; self.horas_ok = [0] * 24; self.horas_falla = [0] * 24
        msg = re.sub(r"^\d{1,2}:\d{2}:\d{2}\s+", "", msg.strip())
        if not msg: return
        if tipo is None:
            if RE_FALLA.search(msg): tipo = "falla"
            elif self.cfg.get("texto_ok") and self.cfg["texto_ok"].lower() in msg.lower(): tipo = "ok"
            else: tipo = "info"
        with self.lock:
            self.lineas.append((t, tipo, msg)); self.ultimo_msg = msg
            if tipo == "ok":
                self.ultima = self.ultima_ok = t; self.ok_hoy += 1; self.horas_ok[t.hour] += 1; self.alerta = ""
            elif tipo == "falla":
                self.ultima = t; self.fallos_hoy += 1; self.horas_falla[t.hour] += 1; self.alerta = msg[:80]
        self.central.registro.append((t, tipo, self.cfg.get("corto") or self.nombre.split()[0], msg))
        escribir_log(f"[{self.nombre}] {msg}")

    # --- procesos
    def _lanzar(self, args, oculto=True):
        cmd = [python_exe(), "-u"] + list(args)
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")
        return subprocess.Popen(cmd, cwd=self.carpeta(), env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                stdin=subprocess.DEVNULL, creationflags=SIN_VENTANA if oculto else 0,
                                text=True, encoding="utf-8", errors="replace", bufsize=1)

    def _leer_salida(self, proc):
        for linea in proc.stdout:
            self.anotar(linea)
        code = proc.wait()
        if getattr(proc, "a_proposito", False):
            return                      # lo cerró la Central (pausa, leer ahora, reinicio): no es una falla
        self._termino(code)

    def _termino(self, code):
        if self.continuo:
            if self.pausado or self.central.saliendo:
                return
            if code == 2:
                self.anotar("Había otro robot abierto: lo cierro y vuelvo a intentar", "info")
                self.cerrar_huerfano()
                self.reinicio_en = ahora() + dt.timedelta(seconds=3); return
            else:
                self.anotar(f"El robot se detuvo (código {code}). Se vuelve a abrir en {REINTENTO_SEG} s", "falla")
            self.reinicio_en = ahora() + dt.timedelta(seconds=REINTENTO_SEG)
        else:
            dur = (ahora() - self.ejecutando_desde).total_seconds() if self.ejecutando_desde else 0
            if code == 0:
                self.anotar(f"Corrida terminada bien ({duracion(dur)})", "ok")
            else:
                self.anotar(f"La corrida falló (código {code})", "falla")
            self.ejecutando_desde = None; self.calcular_proxima_prog()

    def arrancar(self):
        if self.libre or self.vivo(): return
        if not self.cfg.get("comando"):
            self.anotar("Falta el comando en robots.json", "falla"); return
        self.cerrar_huerfano()
        try:
            self.proc = self._lanzar(self.cfg["comando"])
            meter_en_trabajo(self.proc.pid)
        except OSError as e:
            self.anotar(f"No se pudo abrir: {e}", "falla"); self.reinicio_en = ahora() + dt.timedelta(seconds=REINTENTO_SEG); return
        self.desde = self.desde or ahora(); self.reinicio_en = None
        if not self.continuo: self.ejecutando_desde = ahora(); self.ultima = ahora()
        self.anotar("Arrancado" if self.continuo else "Ejecutando ahora", "info")
        threading.Thread(target=self._leer_salida, args=(self.proc,), daemon=True).start()

    def ruta_candado(self):
        c = self.cfg.get("candado")
        if not c and self.continuo and "robot_tecnicos.py" in (self.cfg.get("comando") or []):
            c = "%LOCALAPPDATA%/RobotTecnicosEnVivo/robot.lock"
        return os.path.expandvars(c) if c else None

    def cerrar_huerfano(self):
        """Si quedó abierto un robot de antes (de una Central cerrada o del .bat viejo), se cierra para manejarlo desde aquí."""
        ruta = self.ruta_candado()
        if not ruta or not os.path.exists(ruta):
            return
        try:
            pid = int(open(ruta).read().strip() or 0)
        except (OSError, ValueError):
            return
        if pid and pid != os.getpid() and pid_vivo(pid) and not (self.proc and self.proc.pid == pid):
            matar_pid(pid); time.sleep(2)
            self.anotar("Había un robot abierto por fuera de la Central: lo cerré y lo abro desde aquí", "info")

    def detener(self, motivo="Detenido"):
        p = self.proc
        if p and p.poll() is None:
            p.a_proposito = True
            try:
                if ES_WIN:
                    subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True, creationflags=SIN_VENTANA)
                else:
                    p.terminate()
                p.wait(timeout=15)
            except Exception:
                pass
            self.anotar(motivo, "info")

    def ejecutar_ahora(self):
        if self.libre: return
        self.pausado = False
        if self.continuo:
            self.detener("Lectura inmediata pedida desde la Central"); self.reinicio_en = None; self.arrancar()
        elif not self.vivo():
            self.arrancar()

    def pausar(self):
        if self.libre: return
        if self.pausado:
            self.pausado = False; self.anotar("Reanudado", "info")
            if self.continuo: self.arrancar()
            else: self.calcular_proxima_prog()
        else:
            self.pausado = True; self.forzado = None; self.detener("Pausado desde la Central")

    def reiniciar(self):
        if self.libre: return
        self.pausado = False; self.alerta = ""; self.reinicios += 1
        self.detener("Reiniciando"); self.reinicio_en = None
        if self.continuo: self.arrancar()
        else: self.calcular_proxima_prog()

    def sesion_google(self):
        args = self.cfg.get("sesion_google")
        if not args: return False
        estaba = not self.pausado
        self.pausado = True; self.detener("Pausado para iniciar sesión en Google")
        self.anotar("Abriendo el Chrome del robot para iniciar sesión...", "info")
        try:
            p = subprocess.Popen([python_exe()] + list(args), cwd=self.carpeta(), creationflags=VENTANA_NUEVA)
            p.wait()
            self.anotar("Sesión de Google: ventana cerrada" + (" (OK)" if p.returncode == 0 else f" (código {p.returncode})"),
                        "info" if p.returncode == 0 else "falla")
        except OSError as e:
            self.anotar(f"No se pudo abrir la sesión de Google: {e}", "falla")
        if estaba:
            self.pausado = False; self.arrancar()
        return True

    # --- ciclo (cada 0,5 s)
    def vigilar(self):
        if self.libre or self.pausado: return
        dentro = self.dentro()
        if self.continuo:
            if not dentro:
                if self.vivo(): self.detener("Fuera de horario: robot en pausa hasta la hora de inicio")
                return
            if not self.vivo() and (self.reinicio_en is None or ahora() >= self.reinicio_en):
                if self.reinicio_en is not None: self.reinicios += 1
                self.arrancar()
        else:
            if self.proxima_prog is None: self.calcular_proxima_prog()
            if dentro and self.proxima_prog and ahora() >= self.proxima_prog and not self.vivo():
                self.arrancar(); self.proxima_prog = None

    # --- estado guardado (para no perder los conteos al reabrir)
    def a_dict(self):
        return {"dia": str(self.dia), "ok": self.ok_hoy, "fallos": self.fallos_hoy, "horas_ok": self.horas_ok,
                "horas_falla": self.horas_falla, "ultima_ok": self.ultima_ok.isoformat() if self.ultima_ok else None,
                "pausado": self.pausado}

    def de_dict(self, d):
        if not d or d.get("dia") != str(ahora().date()):
            self.pausado = bool(d and d.get("pausado")); return
        self.ok_hoy = d.get("ok", 0); self.fallos_hoy = d.get("fallos", 0)
        self.horas_ok = d.get("horas_ok", [0] * 24); self.horas_falla = d.get("horas_falla", [0] * 24)
        self.pausado = bool(d.get("pausado"))
        if d.get("ultima_ok"):
            try: self.ultima_ok = dt.datetime.fromisoformat(d["ultima_ok"])
            except ValueError: pass


# ---------------------------------------------------------------- actualización automática
def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(65536), b""): h.update(b)
    return h.hexdigest()


def bajar(url, timeout=20):
    req = urllib.request.Request(url + ("&" if "?" in url else "?") + f"t={int(time.time())}", headers={"Cache-Control": "no-cache", "User-Agent": "CIC-Central"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def buscar_actualizacion(base):
    """Devuelve (version, {archivo: bytes}) con los archivos que cambiaron, o (version, {}) si no hay cambios."""
    man = json.loads(bajar(base + "version.json").decode("utf-8"))
    cambios = {}
    for nombre, hash_ in man.get("archivos", {}).items():
        if "/" in nombre or "\\" in nombre or nombre.startswith("."):
            continue
        ruta = os.path.join(CARPETA, nombre)
        if os.path.exists(ruta) and sha256(ruta) == hash_:
            continue
        datos = bajar(base + nombre)
        if hashlib.sha256(datos).hexdigest() != hash_:
            raise ValueError(f"{nombre} llegó dañado (no coincide la huella)")
        cambios[nombre] = datos
    return man.get("version", "?"), cambios


def instalar_archivos(cambios):
    for nombre, datos in cambios.items():
        ruta = os.path.join(CARPETA, nombre); tmp = ruta + ".nuevo"
        with open(tmp, "wb") as f:
            f.write(datos)
        if os.path.exists(ruta):
            try: os.replace(ruta, ruta + ".anterior")
            except OSError: pass
        os.replace(tmp, ruta)


# ---------------------------------------------------------------- control desde el celular (Supabase)
def leer_env():
    """SUPABASE_URL y SUPABASE_SECRET_KEY del .env del robot (el mismo que usa robot_tecnicos.py)."""
    d = CARPETA
    while True:
        ruta = os.path.join(d, ".env")
        if os.path.isfile(ruta):
            pares = {}
            with open(ruta, encoding="utf-8") as f:
                for linea in f:
                    if "=" in linea and not linea.lstrip().startswith("#"):
                        k, v = linea.split("=", 1); pares[k.strip()] = v.strip().strip('"')
            return pares
        padre = os.path.dirname(d)
        if padre == d:
            return {}
        d = padre


def iso(t):
    return t.astimezone().isoformat(timespec="seconds") if t else None


class Remoto:
    """Cada REMOTO_SEG: sube el estado de la Central y trae las órdenes que July manda desde la app."""
    def __init__(self, central):
        self.c = central; self.pendientes = collections.deque(); self.hechas = collections.deque()
        self.ultimo_ok = None; self.error = ""
        env = leer_env(); url, clave = env.get("SUPABASE_URL"), env.get("SUPABASE_SECRET_KEY")
        self.url = url.rstrip("/") if url else None
        self.h = {"apikey": clave or "", "Content-Type": "application/json", "User-Agent": "CIC-Central"}
        if clave and clave.startswith("eyJ"):
            self.h["Authorization"] = f"Bearer {clave}"
        self.activo = bool(url and clave)

    def pedir(self, metodo, ruta, cuerpo=None, extra=None):
        req = urllib.request.Request(self.url + ruta, method=metodo, headers=dict(self.h, **(extra or {})),
                                     data=json.dumps(cuerpo).encode("utf-8") if cuerpo is not None else None)
        with urllib.request.urlopen(req, timeout=20) as r:
            t = r.read().decode("utf-8")
            return json.loads(t) if t.strip() else None

    def estado(self):
        rob = []
        for r in self.c.robots:
            if r.libre: continue
            rob.append({"id": r.cfg.get("id"), "nombre": r.nombre, "estado": r.estado(), "pausado": r.pausado,
                        "horario": r.cfg.get("horario", "siempre"), "forzado": bool(r.forzado == ahora().date()),
                        "ultima_ok": iso(r.ultima_ok), "ok_hoy": r.ok_hoy, "fallos_hoy": r.fallos_hoy,
                        "alerta": r.alerta, "mensaje": (r.ultimo_msg or "")[:160]})
        return {"equipo": self.c.equipo, "version": VERSION, "robots": rob, "despertar": self.c.despertar,
                "actualizado": iso(ahora())}

    def ciclo(self):
        self.pedir("POST", "/rest/v1/central_estado?on_conflict=equipo", self.estado(),
                   {"Prefer": "resolution=merge-duplicates,return=minimal"})
        while self.hechas:
            oid, res = self.hechas.popleft()
            self.pedir("PATCH", f"/rest/v1/central_ordenes?id=eq.{oid}", {"atendida": iso(ahora()), "resultado": res},
                       {"Prefer": "return=minimal"})
        nuevas = self.pedir("GET", "/rest/v1/central_ordenes?atendida=is.null&order=id.asc&limit=5") or []
        ya = {o["id"] for o in self.pendientes}
        for o in nuevas:
            if o["id"] not in ya:
                self.pendientes.append(o)

    def correr(self):
        while not self.c.saliendo:
            try:
                self.ciclo(); self.ultimo_ok = ahora(); self.error = ""
            except Exception as e:
                self.error = str(e)[:80]
            for _ in range(REMOTO_SEG * 4):
                if self.c.saliendo or self.hechas: break
                time.sleep(0.25)
        try:
            e = self.estado(); e["robots"] = [dict(x, estado="central cerrada") for x in e["robots"]]
            self.pedir("POST", "/rest/v1/central_estado?on_conflict=equipo", e,
                {"Prefer": "resolution=merge-duplicates,return=minimal"})
        except Exception:
            pass

    def aplicar(self):
        """Se llama desde el ciclo principal (así no choca con las teclas)."""
        while self.pendientes:
            o = self.pendientes.popleft()
            quien = (o.get("pedido_por") or "la app").split("@")[0]
            r = next((x for x in self.c.robots if x.cfg.get("id") == o.get("robot") and not x.libre), None)
            if not r:
                self.hechas.append((o["id"], "No hay un robot con ese nombre en este PC")); continue
            orden = o.get("orden")
            if orden == "encender":
                r.pausado = False; r.forzado = ahora().date(); r.alerta = ""
                if r.continuo and not r.vivo(): r.reinicio_en = None; r.arrancar()
                res = "Encendido" + ("" if en_horario(r.cfg.get("horario")) else " (fuera de horario: queda prendido hasta medianoche)")
            elif orden == "pausar":
                r.pausado = True; r.forzado = None; r.detener(f"Pausado desde el celular ({quien})"); res = "Pausado"
            elif orden == "leer_ahora":
                r.forzado = ahora().date() if not en_horario(r.cfg.get("horario")) else r.forzado
                r.ejecutar_ahora(); res = "Leyendo ahora"
            elif orden == "reiniciar":
                r.reiniciar(); res = "Reiniciado"
            elif orden == "horario":
                h = normalizar_horario(o.get("valor") or "")
                if h:
                    r.cfg["horario"] = h; guardar_config(self.c.conf); res = f"Horario guardado: {h}"
                else:
                    res = "No entendí ese horario: no se cambió nada"
            else:
                res = "Orden desconocida"
            r.anotar(f"Desde el celular ({quien}): {res}", "info")
            self.c.decir(f"Orden desde el celular: {res}", 8); self.c.guardar()
            self.hechas.append((o["id"], res))


# ---------------------------------------------------------------- despertar solo (Windows)
def configurar_despertar(carpeta=None):
    """Sin suspensión con el cargador puesto, tapa cerrada = no hacer nada, temporizadores de activación permitidos
    y una tarea de Windows que despierta el PC a HORA_DESPERTAR y abre la Central si estaba cerrada.
    Devuelve un texto corto con lo que quedó (se ve en la app)."""
    if not ES_WIN:
        return "solo en Windows"
    carpeta = carpeta or CARPETA
    malos = []
    for args in (["/change", "standby-timeout-ac", "0"], ["/change", "hibernate-timeout-ac", "0"],
                 ["/setacvalueindex", "SCHEME_CURRENT", "SUB_BUTTONS", "LIDACTION", "0"],
                 ["/setacvalueindex", "SCHEME_CURRENT", "SUB_SLEEP", "RTCWAKE", "1"],
                 ["/setactive", "SCHEME_CURRENT"]):
        p = subprocess.run(["powercfg"] + args, capture_output=True, text=True, creationflags=SIN_VENTANA)
        if p.returncode != 0: malos.append(args[1] if args[0] == "/change" else args[-2] if len(args) > 2 else "activar")
    exe = python_exe(); pyw = os.path.join(os.path.dirname(exe), "pythonw.exe")
    if not os.path.exists(pyw): pyw = exe
    usuario = (os.environ.get("USERDOMAIN", "") + "\\" + os.environ.get("USERNAME", "")).strip("\\")
    hoy = ahora().date().isoformat()
    esc = lambda x: x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
    xml = f"""<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo><Description>Despierta el PC a las {HORA_DESPERTAR} para que la Central de robots CIC lea desde temprano. Si la Central está cerrada, la abre.</Description></RegistrationInfo>
  <Triggers><CalendarTrigger><StartBoundary>{hoy}T{HORA_DESPERTAR}:00</StartBoundary><Enabled>true</Enabled><ScheduleByDay><DaysInterval>1</DaysInterval></ScheduleByDay></CalendarTrigger></Triggers>
  <Principals><Principal id="Author"><UserId>{esc(usuario)}</UserId><LogonType>InteractiveToken</LogonType><RunLevel>LeastPrivilege</RunLevel></Principal></Principals>
  <Settings><MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy><DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries><StopIfGoingOnBatteries>false</StopIfGoingOnBatteries><StartWhenAvailable>true</StartWhenAvailable><WakeToRun>true</WakeToRun><ExecutionTimeLimit>PT10M</ExecutionTimeLimit><Enabled>true</Enabled></Settings>
  <Actions Context="Author"><Exec><Command>{esc(pyw)}</Command><Arguments>"{esc(os.path.join(carpeta, 'central.py'))}" --despertar</Arguments><WorkingDirectory>{esc(carpeta)}</WorkingDirectory></Exec></Actions>
</Task>
"""
    ruta = os.path.join(carpeta, "logs", "tarea_despertar.xml"); os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-16") as f:
        f.write(xml)
    p = subprocess.run(["schtasks", "/Create", "/TN", TAREA_DESPERTAR, "/XML", ruta, "/F"], capture_output=True, text=True,
                       creationflags=SIN_VENTANA)
    tarea = p.returncode == 0
    if not tarea: escribir_log(f"No se pudo crear la tarea {TAREA_DESPERTAR}: {(p.stdout or '') + (p.stderr or '')}".strip())
    txt = (f"despierta {HORA_DESPERTAR}" if tarea else "SIN tarea de despertar") + \
          (" · sin suspensión con cargador" if not malos else f" · energía sin cambiar ({', '.join(malos)}): requiere administrador")
    escribir_log("Despertar solo: " + txt)
    return txt


def despertar():
    """Lo corre la tarea de Windows al despertar el PC: si la Central no está abierta, la abre."""
    try:
        with open(CANDADO) as f:
            if pid_vivo(int(f.read().strip() or 0)):
                escribir_log("Despertar: la Central ya estaba abierta"); return 0
    except (OSError, ValueError):
        pass
    escribir_log("Despertar: la Central estaba cerrada, se abre")
    subprocess.Popen(["cmd", "/c", "start", "", os.path.join(CARPETA, "CENTRAL DE ROBOTS.bat")], cwd=CARPETA,
                     creationflags=SIN_VENTANA)
    return 0


def asegurar_despertar(central):
    archivo = os.path.join(CARPETA, "despertar.json")
    try:
        with open(archivo, encoding="utf-8") as f:
            d = json.load(f)
        if d.get("ver") == DESPERTAR_VER and d.get("carpeta") == CARPETA and d.get("hora") == HORA_DESPERTAR:
            central.despertar = d.get("texto", ""); return
    except (OSError, ValueError):
        pass
    try:
        txt = configurar_despertar()
    except Exception as e:
        txt = f"error al configurar: {str(e)[:60]}"
    central.despertar = txt
    central.registro.append((ahora(), "info", "CENTRAL", "Despertar solo: " + txt))
    if "SIN tarea" not in txt and "error" not in txt:
        try:
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump({"ver": DESPERTAR_VER, "carpeta": CARPETA, "hora": HORA_DESPERTAR, "texto": txt}, f)
        except OSError:
            pass


# ---------------------------------------------------------------- la central
class Central:
    def __init__(self):
        self.conf = leer_config()
        self.registro = collections.deque(maxlen=200)
        self.saliendo = False; self.sel = 0; self.ver_log = False; self.aviso = ""; self.aviso_hasta = 0
        self.confirmar_salir = 0; self.inicio = ahora(); self.cuadro = 0
        self.reiniciar_central = False; self.ult_revision = 0; self.estado_act = ""; self.revisando = False
        self.robots = [Robot(c, self) for c in self.conf["robots"]]
        try:
            with open(ESTADO, encoding="utf-8") as f:
                est = json.load(f)
            for r in self.robots: r.de_dict(est.get(r.cfg["id"]))
        except (OSError, ValueError):
            pass
        self.equipo = os.environ.get("COMPUTERNAME") or socket.gethostname()
        self.despertar = ""
        self.remoto = Remoto(self)

    def guardar(self):
        try:
            with open(ESTADO, "w", encoding="utf-8") as f:
                json.dump({r.cfg["id"]: r.a_dict() for r in self.robots}, f)
        except OSError:
            pass

    def decir(self, txt, seg=4):
        self.aviso = txt; self.aviso_hasta = time.time() + seg

    def en_hilo(self, fn):
        threading.Thread(target=fn, daemon=True).start()

    def revisar_actualizacion(self, manual=False):
        if self.revisando: return
        self.revisando = True; self.ult_revision = time.time()
        try:
            base = self.conf.get("actualizar_url", ACTUALIZAR_URL)
            if not base:
                return
            version, cambios = buscar_actualizacion(base)
            if not cambios:
                self.estado_act = f"al día · v{VERSION}"
                if manual: self.decir(f"Ya tienes la última versión ({VERSION})")
                return
            nombres = ", ".join(cambios)
            instalar_archivos(cambios)
            escribir_log(f"Actualización {version} instalada: {nombres}")
            self.registro.append((ahora(), "ok", "CENTRAL", f"Actualizada a la versión {version} ({nombres})"))
            # robots cuyo archivo cambió: se reinician
            for r in self.robots:
                cmd = r.cfg.get("comando") or []
                if any(c in cambios for c in cmd) and not r.pausado:
                    r.anotar(f"Programa actualizado a la versión {version}: reiniciando", "info")
                    r.detener("Reiniciando por actualización"); r.reinicio_en = None; r.arrancar()
            if "central.py" in cambios or "robots.json" in cambios:
                self.decir(f"Versión {version} instalada: la Central se reabre…", 10)
                time.sleep(2); self.reiniciar_central = True; self.saliendo = True
            else:
                self.decir(f"Actualizada a la versión {version}", 8)
        except Exception as e:
            self.estado_act = "sin conexión para actualizar"
            if manual: self.decir(f"No se pudo buscar actualización: {str(e)[:60]}", 8)
        finally:
            self.revisando = False

    # ----------------------------------------- dibujo
    def cabecera(self):
        activos = sum(1 for r in self.robots if r.estado() in ("trabajando", "ejecutando", "esperando", "iniciando"))
        alertas = sum(1 for r in self.robots if r.estado() in ("con alerta", "detenido"))
        conf = sum(1 for r in self.robots if not r.libre)
        t = Table.grid(expand=True); t.add_column(); t.add_column(justify="right")
        der = Text.assemble((f"● {activos} activo{'s' if activos != 1 else ''}  ", f"bold {VER}"))
        if alertas: der.append(f"▲ {alertas} alerta{'s' if alertas > 1 else ''}  ", style=f"bold {AMB}")
        dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
        meses = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
        n = ahora()
        der.append(f"  {dias[n.weekday()]} {n.day} {meses[n.month-1]}  ", style=GR); der.append(f"{n:%H:%M:%S} ", style=f"bold {TXT}")
        t.add_row(Text.assemble((" ◆ CIC ", f"bold white on {AZ2}"), ("  CENTRAL DE ROBOTS", f"bold {TXT}"),
                                (f"   {conf} configurado{'s' if conf != 1 else ''} · {self.equipo} · v{VERSION}", GR),
                                *([("  · celular conectado", VER)] if self.remoto.ultimo_ok and (n - self.remoto.ultimo_ok).total_seconds() < 90
                                  else [("  · celular sin conexión", AMB)] if self.remoto.activo else [])), der)
        return Panel(t, style=f"on {NAV}", border_style=AZ2, box=box.HEAVY_HEAD)

    def hub(self, ancho, alto):
        CW, CH = max(50, ancho), max(24, alto)
        g = [[(" ", None)] * CW for _ in range(CH)]
        f = self.cuadro
        NEON = "#3EF0A8"; MAG = "#F5B82E"; ACERO = "#5B6B7A"; ACERO2 = "#2C3A47"; LLAMA = "#FF8A3D"

        def put(x, y, s, st):
            for i, ch in enumerate(s):
                if 0 <= x + i < CW and 0 <= y < CH and ch != "\0": g[y][x + i] = (ch, st)

        def mezcla(c1, c2, t):
            a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
            return "#" + "".join(f"{round(a[k] + (b[k] - a[k]) * t):02X}" for k in range(3))

        def energia(x0, y0, x1, y1, col, viva):
            n = max(abs(x1 - x0), abs(y1 - y0) * 2)
            if n == 0: return
            pts = []
            for k in range(0, n + 1, 2):
                x = round(x0 + (x1 - x0) * k / n); y = round(y0 + (y1 - y0) * k / n)
                if not pts or pts[-1] != (x, y): pts.append((x, y))
            horiz = abs(x1 - x0) >= abs(y1 - y0) * 2
            for j, (x, y) in enumerate(pts):
                if not (0 <= x < CW and 0 <= y < CH) or g[y][x][0] != " ": continue
                if viva:
                    fase = (j - f) % 6
                    ch = ("━" if horiz else "┃") if fase < 2 else ("╍" if horiz else "╏")
                    st = f"bold {col}" if fase == 0 else (col if fase == 1 else ACERO2)
                else:
                    ch, st = ("╌" if horiz else "╎"), ACERO2
                g[y][x] = (ch, st)

        cx, cy = CW // 2, CH // 2 - 1
        # ---- núcleo: emblema CIC en pixeles con anillo orbital que gira (como el aro del logo)
        alto_px = max(20, (CH - 13) * 2)                  # deja sitio al robot de arriba y al texto de abajo
        ancho_px = max(10, min(CW // 6, int(alto_px / 1.55 * 0.40)))
        if getattr(self, "_emb_ancho", None) != ancho_px:
            self._emb = crear_emblema(ancho_px); self._emb_ancho = ancho_px
        EMB = self._emb
        EH = len(EMB) // 2; EW = len(EMB[0]); ex0 = cx - EW // 2; ey0 = max(10, 10 + (CH - 13 - EH) // 2)
        rx, ry = round(EW * 0.85), max(3.0, EH * 0.24); oy = ey0 + round(EH * 0.72)
        def anillo(delante):
            for k in range(120):
                a = math.radians(k * 3)
                frente = math.sin(a) > 0
                if frente != delante: continue
                x = round(cx + rx * math.cos(a)); y = round(oy + ry * math.sin(a))
                if not (0 <= x < CW and 0 <= y < CH): continue
                dist = (k * 3 - f * 14) % 360
                if dist < 40: ch, st = "▬", f"bold {NEON}" if dist < 15 else "#1FBF86"
                elif dist < 80: ch, st = "▬", "#127A57"
                else: ch, st = ("▬" if delante else "·"), ("#1D5E48" if delante else "#163B30")
                if delante or g[y][x][0] == " ": g[y][x] = (ch, st)
        anillo(False)
        late = 0.5 + 0.5 * math.sin(f / 3)
        def color_px(c, fila):
            if c == "g": return mezcla("#2EE6A6", "#087A48", fila / len(EMB))
            if c == "G": return "#06522F"
            if c == "w": return mezcla("#9FFFE0", "#FFFFFF", late)
            if c == "f":
                return mezcla("#16B07A", "#7CF5C3", max(0.0, min(1.0, 0.45 + 0.35 * math.sin(f / 2 - fila / 3) - fila / (3 * EH))))
            return None
        for fy in range(EH):
            for fx in range(EW):
                arriba = color_px(EMB[2 * fy][fx], 2 * fy); abajo = color_px(EMB[2 * fy + 1][fx], 2 * fy + 1)
                x, y = ex0 + fx, ey0 + fy
                if not (0 <= x < CW and 0 <= y < CH) or (arriba is None and abajo is None): continue
                if arriba and abajo: g[y][x] = ("▀", f"{arriba} on {abajo}")
                elif arriba: g[y][x] = ("▀", arriba)
                else: g[y][x] = ("▄", abajo)
        anillo(True)
        # destellos alrededor
        for k in range(3):
            a = math.radians(f * 8 + k * 120)
            x = round(cx + rx + 4 * math.cos(a) * 0 + (rx + 4) * math.cos(a) - rx); y = round(oy - 2 + (ry + 3) * math.sin(a))
            if 0 <= x < CW and 0 <= y < CH and g[y][x][0] == " ": g[y][x] = ("✦", MAG if k == 0 else NEON)
        malos = [r for r in self.robots if r.estado() in ("con alerta", "detenido")]
        put(cx - 8, min(CH - 2, ey0 + EH + 1), "CENTRAL DE ROBOTS", f"bold {TXT}")
        resumen = "● sistemas en línea" if not malos else f"▲ revisar: {malos[0].nombre.title()}"
        put(cx - len(resumen) // 2, min(CH - 1, ey0 + EH + 2), resumen, f"bold {VER if not malos else AMB}")

        # robots
        lado = max(13, CW // 7)
        pos = [(cx, 1), (lado, 5), (CW - lado, 5), (lado, CH - 10), (CW - lado, CH - 10)]
        for i, (r, (x, y)) in enumerate(zip(self.robots, pos)):
            est = r.estado(); col, lab, _, _ = ESTADOS[est]
            viva = est in ("trabajando", "ejecutando"); apagado = r.libre
            if i == 0: a0, b0, a1, b1 = cx, y + 8, cx, ey0 - 1
            else:
                a0 = x + (6 if x < cx else -6); b0 = y + 3; a1 = cx + (-10 if x < cx else 10); b1 = cy + (-4 if y < cy else 4)
            energia(a0, b0, a1, b1, col, viva)
            cuerpo = ACERO2 if apagado else ACERO
            brillo = col if not apagado else ACERO2
            sx = x - 4
            # antena
            put(sx + 4, y - 1, "▲" if (f // 3) % 2 == 0 or not viva else "△", f"bold {brillo}")
            put(sx, y,     "  ▄███▄  ", cuerpo)
            put(sx, y + 1, " ██▀▀▀██ ", cuerpo)
            # visor que escanea
            visor = ["▬"] * 5
            if viva: visor[(f // 2) % 5] = "█"
            elif est == "con alerta": visor = list("▲ ▲ ▲") if (f // 3) % 2 == 0 else list("     ")
            elif est == "detenido": visor = list("✕   ✕")
            elif est in ("pausado", "fuera de horario"): visor = list("─ ─ ─")
            elif apagado: visor = list("     ")
            put(sx, y + 2, " █", cuerpo); put(sx + 2, y + 2, "▐", cuerpo)
            for k, ch in enumerate(visor):
                put(sx + 2 + k, y + 2, ch, f"bold {brillo}" if ch in "█▲✕" else brillo)
            put(sx + 7, y + 2, "█ ", cuerpo)
            put(sx, y + 3, " ▀█▄▄▄█▀ ", cuerpo)
            # propulsores
            llama = ("▾", "▿")[(f // 2) % 2] if viva else " "
            put(sx + 2, y + 4, "▀", cuerpo); put(sx + 6, y + 4, "▀", cuerpo)
            put(sx + 2, y + 5, llama, LLAMA); put(sx + 6, y + 5, llama, LLAMA)
            if i == self.sel:
                c2 = NEON if (f // 2) % 2 == 0 else AZ
                put(sx - 2, y - 2, "╭─", c2); put(sx + 9, y - 2, "─╮", c2); put(sx - 2, y + 5, "╰─", c2); put(sx + 9, y + 5, "─╯", c2)
            nom = f"{i+1} · {r.nombre}"[:30]
            put(x - len(nom) // 2, y + 6, nom, f"bold {TXT if not apagado else GR}")
            p = r.proxima(); extra = ""
            if est == "trabajando" and p: extra = f"  ·  en {max(0, int((p - ahora()).total_seconds()))} s"
            elif est == "esperando" and p: extra = f"  ·  {hhmm(p)}"
            elif est == "detenido" and r.reinicio_en: extra = f"  ·  reabre en {max(0, int((r.reinicio_en - ahora()).total_seconds()))} s"
            s = (lab + extra)[:34]
            put(x - len(s) // 2, y + 7, s, col)
        t = Text()
        for y in range(CH):
            for ch, st in g[y]: t.append(ch, style=st)
            if y < CH - 1: t.append("\n")
        return t

    def sparkline(self, r):
        h = ahora().hour; t = Text()
        mx = max(1, max(r.horas_ok))
        barras = "▁▂▃▄▅▆▇█"
        for i in range(24):
            if i > h: t.append("·", style=LIN); continue
            if r.horas_falla[i]: t.append("▲", style=AMB); continue
            v = r.horas_ok[i]
            t.append(barras[min(7, int(v / mx * 7))] if v else "▁", style=VER if v else LIN)
        return t

    def detalle(self):
        r = self.robots[self.sel]; est = r.estado(); col, lab, _, _ = ESTADOS[est]
        titulo = f"[bold white on {AZ2}] {self.sel+1} [/] [bold {TXT}]{r.nombre}[/]"
        if r.libre:
            return Panel(Group(Text("Espacio libre para un robot nuevo.", style=GR), Text(""),
                               Text("Cuando lo tengamos, se agrega en robots.json y aparece aquí.", style=GR)),
                         title=titulo, title_align="left", border_style=LIN, box=box.ROUNDED, padding=(1, 2))
        if self.ver_log:
            t = Text()
            with r.lock:
                lineas = list(r.lineas)[-30:]
            for (h, tipo, m) in lineas:
                t.append(f"{h:%H:%M:%S} ", style=GR)
                t.append("✔ " if tipo == "ok" else "▲ " if tipo == "falla" else "· ", style=VER if tipo == "ok" else AMB if tipo == "falla" else GR)
                t.append(m[:70] + "\n", style=TXT)
            return Panel(t or Text("Sin registro todavía.", style=GR), title=titulo + "  [dim]registro (V para volver)[/]",
                         title_align="left", border_style=AZ, box=box.ROUNDED, padding=(0, 1))
        p = r.proxima(); cab = Text()
        if est == "trabajando" and p:
            falta = max(0, (p - ahora()).total_seconds()); total = r.cfg.get("cada_seg", 60)
            cab = Group(Text(f"PRÓXIMA LECTURA EN {int(falta)} s", style=f"bold {AZ}"),
                        ProgressBar(total=total, completed=total - min(total, falta), width=36, complete_style=VER, style=LIN))
        elif est == "esperando" and p:
            cab = Text(f"PRÓXIMA CORRIDA {hhmm(p)}", style=f"bold {AZ}")
        elif est in ("con alerta", "detenido"):
            cab = Text(("▲ " + (r.alerta or "Sin lecturas buenas recientes"))[:60], style=f"bold {AMB if est == 'con alerta' else ROJ}")
        elif est == "pausado":
            cab = Text("EN PAUSA · P para reanudar", style=f"bold {GR}")
        elif est == "fuera de horario":
            cab = Text(f"FUERA DE HORARIO · {r.cfg.get('horario')}", style=f"bold {GR}")
        else:
            cab = Text(lab.upper(), style=f"bold {col}")
        g = Table.grid(padding=(0, 2)); g.add_column(style=GR, width=11); g.add_column(style=TXT)
        g.add_row("Estado", Text(lab, style=col))
        g.add_row("Qué hace", r.cfg.get("descripcion", "—"))
        if r.continuo: g.add_row("Cada", f"{r.cfg.get('cada_seg', 60)} segundos")
        elif r.cfg.get("cada_min"): g.add_row("Cada", f"{r.cfg['cada_min']} min")
        else: g.add_row("A las", ", ".join(r.cfg.get("horas", [])) or "—")
        g.add_row("Horario", r.cfg.get("horario", "siempre"))
        g.add_row("Última", (hhmmss(r.ultima_ok) + "  ✔ OK") if r.ultima_ok else "—")
        g.add_row("Hoy", Text.assemble((f"{r.ok_hoy} ok", VER), (f"  ·  {r.fallos_hoy} fallos", ROJ if r.fallos_hoy else GR)))
        if r.desde and r.vivo(): g.add_row("En marcha", f"desde {hhmm(r.desde)} · {duracion((ahora() - r.desde).total_seconds())}")
        if r.reinicios: g.add_row("Reinicios", str(r.reinicios))
        g.add_row("Equipo", self.equipo)
        if r.cfg.get("conexiones"):
            ok = est == "trabajando"
            g.add_row("Conexión", Text("   ".join(f"{c} {'✔' if ok else '?'}" for c in r.cfg["conexiones"]), style=VER if ok else GR))
        ultimo = Text(("Último: " + r.ultimo_msg)[:62], style=GR) if r.ultimo_msg else Text("")
        return Panel(Group(cab, Text(""), g, Text(""), Text.assemble(("Actividad hoy  ", GR), self.sparkline(r)), ultimo),
                     title=titulo, title_align="left", border_style=AZ, box=box.ROUNDED, padding=(1, 2))

    def proximo(self):
        items = []
        for r in self.robots:
            p = r.proxima()
            if p and not r.libre:
                items.append((p, r.cfg.get("corto") or r.nombre.split()[0], "lectura" if r.continuo else "corrida"))
            if r.reinicio_en and not r.vivo():
                items.append((r.reinicio_en, r.cfg.get("corto") or r.nombre.split()[0], "reabrir"))
        t = Table.grid(padding=(0, 2), expand=True)
        t.add_column(style=f"bold {TXT}", width=9); t.add_column(style=f"bold {AZ}"); t.add_column(style=GR, justify="right")
        for p, n, q in sorted(items)[:5]:
            t.add_row(hhmmss(p) if (p - ahora()).total_seconds() < 3600 else hhmm(p), n, q)
        if not items: t.add_row("—", "Nada programado", "")
        return Panel(t, title="[bold]Lo próximo[/]", title_align="left", border_style=LIN, box=box.ROUNDED, padding=(0, 1))

    def tabla_registro(self, n):
        t = Table.grid(padding=(0, 2), expand=True)
        t.add_column(style=GR, width=8); t.add_column(width=2); t.add_column(style=f"bold {AZ}", width=12); t.add_column(style=TXT, no_wrap=True)
        for (h, tipo, r, m) in list(self.registro)[-n:]:
            t.add_row(hhmmss(h), Text("✔" if tipo == "ok" else "▲" if tipo == "falla" else "·", style=VER if tipo == "ok" else AMB if tipo == "falla" else GR), r, m)
        if not self.registro: t.add_row("", "", "", Text("Sin movimientos todavía.", style=GR))
        return Panel(t, title="[bold]Registro de todos los robots[/]", title_align="left", border_style=LIN, box=box.ROUNDED)

    def atajos(self):
        t = Text(" ")
        if time.time() < self.aviso_hasta:
            t.append(f" {self.aviso} ", style=f"bold {NAV} on {AMB}"); t.append("   ")
        for k, v in [("1-5", "elegir"), ("E", "ejecutar ahora"), ("P", "pausar/reanudar"), ("R", "reiniciar"), ("H", "horario"),
                     ("G", "sesión Google"), ("V", "registro"), ("U", "actualizar"), ("A", "abrir app"), ("Q", "salir")]:
            t.append(f" {k} ", style=f"bold white on {AZ2}"); t.append(f" {v}  ", style=TXT)
        return t

    def pantalla(self, ancho, alto):
        L = Layout()
        reg_alto = 7 if alto >= 40 else 6
        L.split_column(Layout(self.cabecera(), size=3), Layout(name="m"), Layout(self.tabla_registro(reg_alto - 2), size=reg_alto), Layout(self.atajos(), size=1))
        izq = int(ancho * 0.64)
        hub_alto = alto - 3 - reg_alto - 1 - 2
        L["m"].split_row(Layout(Panel(self.hub(izq - 4, hub_alto), title="[bold]Robots[/]", title_align="left", border_style=AZ3,
                                      box=box.ROUNDED, padding=(0, 1)), size=izq), Layout(name="r"))
        L["r"].split_column(Layout(self.detalle()), Layout(self.proximo(), size=8))
        return L

    # ----------------------------------------- teclas
    def tecla(self, k, live):
        k = k.lower()
        r = self.robots[self.sel]
        if k in "12345":
            self.sel = int(k) - 1; self.ver_log = False; return
        if k in ("\t",):
            self.sel = (self.sel + 1) % MAX_ROBOTS; return
        if k == "q":
            if time.time() - self.confirmar_salir < 4:
                self.saliendo = True; return
            self.confirmar_salir = time.time(); self.decir("Pulsa Q otra vez para cerrar: los robots se detienen"); return
        if k == "a":
            webbrowser.open(self.conf.get("app", "https://ciconstructores.github.io/ubicacion/")); self.decir("Abriendo la app en el navegador"); return
        if k == "v":
            self.ver_log = not self.ver_log; return
        if k == "u":
            self.decir("Buscando actualización…", 6); self.en_hilo(lambda: self.revisar_actualizacion(True)); return
        if r.libre:
            self.decir("Ese espacio no tiene robot todavía"); return
        if k == "e":
            self.decir(f"Ejecutando {r.nombre.title()}"); self.en_hilo(r.ejecutar_ahora)
        elif k == "p":
            self.decir(("Reanudando " if r.pausado else "Pausando ") + r.nombre.title()); self.en_hilo(r.pausar)
        elif k == "r":
            self.decir(f"Reiniciando {r.nombre.title()}"); self.en_hilo(r.reiniciar)
        elif k == "g":
            if not r.cfg.get("sesion_google"):
                self.decir("Este robot no usa sesión de Google"); return
            self.decir("Se abre Chrome: entra con la cuenta de rastreo y cierra la ventana", 15); self.en_hilo(r.sesion_google)
        elif k == "h":
            if time.time() - getattr(self, "confirmar_h", 0) < 4:
                self.confirmar_h = 0; self.cambiar_horario(r, live)
            else:
                self.confirmar_h = time.time(); self.decir("Pulsa H otra vez para cambiar el horario")

    def cambiar_horario(self, r, live):
        live.stop()
        con = Console()
        con.clear()
        con.print(Panel(Text.assemble(
            (f"Horario de {r.nombre}\n\n", f"bold {AZ}"),
            ("Actual: ", GR), (str(r.cfg.get("horario", "siempre")) + "\n\n", f"bold {TXT}"),
            ("Escribe por ejemplo:\n", GR),
            ("  siempre              ", TXT), ("todo el día, todos los días\n", GR),
            ("  L-S 06:00-19:00      ", TXT), ("lunes a sábado de 6 a. m. a 7 p. m.\n", GR),
            ("  L-V 07:00-17:30      ", TXT), ("lunes a viernes\n", GR),
            ("  lunes a sabado de 6 a 19   ", TXT), ("también se entiende así\n", GR),
            *(([("\nPara un robot programado también puedes poner las horas de corrida, ej.  horas 07:00,12:00,17:00", GR)]) if not r.continuo else []),
            ("\n\nDeja vacío y Enter para no cambiar nada.", GR)), border_style=AZ, box=box.ROUNDED, padding=(1, 3)))
        try:
            nuevo = input("  Nuevo horario: ").strip()
        except EOFError:
            nuevo = ""
        if nuevo:
            if nuevo.lower().startswith("horas") and not r.continuo:
                r.cfg["horas"] = [h.strip() for h in nuevo[5:].replace(";", ",").split(",") if h.strip()]
                r.calcular_proxima_prog(); msg = "Horas de corrida guardadas: " + ", ".join(r.cfg["horas"])
            else:
                h = normalizar_horario(nuevo)
                if h:
                    r.cfg["horario"] = h; msg = f"Horario guardado: {h}"
                else:
                    msg = "No entendí ese horario: no se cambió nada"
            guardar_config(self.conf)
            r.anotar(msg, "info"); con.print(f"\n  {msg}", style=f"bold {AMB if msg.startswith('No') else VER}"); self.decir(msg, 6)
            time.sleep(1.5)
        if ES_WIN:
            try:
                import ctypes; ctypes.windll.kernel32.FlushConsoleInputBuffer(ctypes.windll.kernel32.GetStdHandle(-10))
            except Exception:
                pass
        self.inicio_teclas = time.time()
        live.start(refresh=True)

    # ----------------------------------------- ciclo principal
    def correr(self):
        consola = Console()
        if ES_WIN:
            leer = teclado_windows()
        else:
            import select, termios, tty
            fd = sys.stdin.fileno(); viejo = termios.tcgetattr(fd); tty.setcbreak(fd)
            leer = lambda: sys.stdin.read(1) if select.select([sys.stdin], [], [], 0)[0] else None
        escribir_log("Central de robots abierta")
        for r in self.robots:
            if not r.libre and not r.pausado and r.continuo: r.arrancar()
        self.en_hilo(lambda: asegurar_despertar(self))
        if self.remoto.activo:
            self.en_hilo(self.remoto.correr)
        else:
            self.registro.append((ahora(), "falla", "CENTRAL", "Sin .env de Supabase: no se puede manejar desde el celular"))
        ultimo_guardado = 0; self.inicio_teclas = time.time(); self.ult_revision = time.time() - REVISAR_ACTUALIZACION_SEG + 15
        try:
            with Live(console=consola, screen=True, auto_refresh=False, redirect_stdout=False) as live:
                while not self.saliendo:
                    self.remoto.aplicar()
                    for r in self.robots: r.vigilar()
                    k = leer()
                    while k:
                        if k in ("\x00", "\xe0"):
                            leer()                      # flechas / teclas especiales: se ignoran
                        elif k == "\x1b":
                            # secuencias que manda la terminal (foco, tamaño, respuestas): se descartan enteras
                            fin = time.time() + 0.05
                            while time.time() < fin:
                                c = leer()
                                if c is None: time.sleep(0.005); continue
                                if c.isalpha() or c in "~@": break
                        elif time.time() - self.inicio_teclas > 1.5:
                            self.tecla(k, live)        # el primer segundo y medio no se aceptan teclas
                        k = leer()
                    w, h = consola.size
                    live.update(self.pantalla(w, h), refresh=True)
                    self.cuadro += 1
                    if time.time() - self.ult_revision > REVISAR_ACTUALIZACION_SEG:
                        self.ult_revision = time.time(); self.en_hilo(self.revisar_actualizacion)
                    if time.time() - ultimo_guardado > 30:
                        self.guardar(); ultimo_guardado = time.time()
                    time.sleep(0.25)
        finally:
            self.saliendo = True
            for r in self.robots: r.detener("Central cerrada")
            time.sleep(1.5 if self.remoto.activo else 0)
            self.guardar(); escribir_log("Central de robots cerrada")
            if not ES_WIN:
                termios.tcsetattr(fd, termios.TCSADRAIN, viejo)


def main():
    if "--despertar" in sys.argv:
        return despertar()
    if "--configurar-despertar" in sys.argv:
        print(configurar_despertar()); return 0
    if ES_WIN:
        os.system("title CIC - Central de robots")
    if not tomar_candado():
        print("La Central de robots ya está abierta en este PC (busca su ventana en la barra de tareas).")
        time.sleep(6); return 2
    c = None
    try:
        c = Central(); c.correr()
    finally:
        try: os.remove(CANDADO)
        except OSError: pass
    return REINICIAR_CODIGO if (c and c.reiniciar_central) else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(0)
