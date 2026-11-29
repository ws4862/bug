
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os
import traceback

ROOT = Path(__file__).resolve().parent
PORT = int(os.environ.get("PORT", "5000"))
HOST = "0.0.0.0"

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
    min-height: 100vh;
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

    let permission = Notification.permission;

    if (permission === "default") {
        permission = await Notification.requestPermission();
    }

    if (permission !== "granted") {
        status.textContent = "NOTIFICATIONS BLOCKED";
        return;
    }

    status.textContent = "WATSITEBUG ACTIVE";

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

# Gerar index.html
(ROOT / "index.html").write_text(HTML, encoding="utf-8")

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def log_message(self, format, *args):
        print("[HTTP]", format % args, flush=True)

    def do_GET(self):
        if self.path == "/":
            self.path = "/index.html"
        super().do_GET()

print("=" * 40, flush=True)
print("       WATSITEBUG SERVER", flush=True)
print("=" * 40, flush=True)
print("HTML criado automaticamente!", flush=True)
print(f"Host: {HOST}", flush=True)
print(f"Porta: {PORT}", flush=True)

try:
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print("Servidor iniciado com sucesso!", flush=True)
    server.serve_forever()

except KeyboardInterrupt:
    print("Servidor encerrado.", flush=True)

except Exception:
    traceback.print_exc()

finally:
    if "server" in globals():
        server.server_close()
