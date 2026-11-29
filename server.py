
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import socket

ROOT = Path(__file__).resolve().parent
PORT = 5000

HTML = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>WatSiteBug</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #080808;
    color: white;
    font-family: Arial, sans-serif;
}

.container { text-align: center; }

h1 {
    font-size: clamp(100px, 22vw, 220px);
    color: #ff3030;
    letter-spacing: -10px;
    text-shadow: 0 0 15px red, 0 0 45px red, 0 0 90px red;
    animation: glitch 2s infinite;
}

p {
    color: #aaa;
    letter-spacing: 6px;
}

.status {
    color: #ff4040;
    font-family: monospace;
    margin-top: 30px;
}

@keyframes glitch {
    0%, 90%, 100% { transform: translateX(0); }
    92% { transform: translateX(-5px); }
    94% { transform: translateX(5px); }
    96% { transform: translateX(-3px); }
}
</style>
</head>

<body>
<div class="container">
    <h1>BUG!</h1>
    <p>WATSITEBUG SYSTEM</p>
    <div class="status" id="status">INICIANDO SISTEMA...</div>
</div>

<script>
async function startBug() {
    const status = document.getElementById("status");

    if (!("Notification" in window)) {
        status.textContent = "NOTIFICATIONS NOT SUPPORTED";
        return;
    }

    status.textContent = "SOLICITANDO PERMISSÃO...";

    let permission = Notification.permission;

    if (permission === "default") {
        permission = await Notification.requestPermission();
    }

    if (permission !== "granted") {
        status.textContent = "NOTIFICAÇÕES BLOQUEADAS";
        return;
    }

    status.textContent = "WATSITEBUG ATIVO";

    function notify() {
        new Notification("WatSiteBug", {
            body: "404 (nada encontrado)",
            tag: "watsitebug-" + Date.now()
        });
    }

    notify();
    setInterval(notify, 2000);
}

startBug();
</script>
</body>
</html>
"""

# Criar HTML automaticamente
(ROOT / "index.html").write_text(HTML, encoding="utf-8")

# Descobrir IP da rede
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
try:
    s.connect(("8.8.8.8", 80))
    IP = s.getsockname()[0]
finally:
    s.close()

# Configurar bug.local
from zeroconf import Zeroconf, ServiceInfo

zc = Zeroconf()
info = ServiceInfo(
    "_http._tcp.local.",
    "WatSiteBug._http._tcp.local.",
    addresses=[socket.inet_aton(IP)],
    port=PORT,
    server="bug.local."
)

zc.register_service(info)

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

print("=" * 35)
print("       WatSiteBug SERVER")
print("=" * 35)
print("HTML criado!")
print(f"Endereço: http://bug.local:{PORT}")
print(f"IP:       http://{IP}:{PORT}")
print("=" * 35)

server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServidor encerrado.")
finally:
    server.server_close()
    zc.unregister_all_services()
    zc.close()
