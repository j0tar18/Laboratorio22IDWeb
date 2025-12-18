"""5. Crear un servidor que responda:
/ HTML estático
/saludo JSON con {"msg": "Hola"}"""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class MiHandler(BaseHTTPRequestHandler):
    HTML_ESTATICO = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Ejercicio 05</title>
    </head>
    <body>
        <div class="container">
            <h1>Ejercicio 05</h1>
            <div class="info-box">
                <p><strong>Laboratorio 22 - Desarrollo Web</strong></p>
                <p>Este servidor responde con HTML y JSON desde el mismo script de Python.</p>
            </div>
            <h2>Rutas disponibles:</h2>
            <ul>
                <li><strong>GET /</strong> - Responde con este HTML estático.</li>
                <li><strong>GET /saludo</strong> - Responde con JSON: <a href="/saludo">Probar /saludo</a></li>
            </ul>
            <h2>Información del sistema:</h2>
            <ul>
                <li>Servidor: <code>http.server</code> nativo [cite: 77]</li>
                <li>Puerto: 8000</li>
            </ul>
        </div>
    </body>
    </html>
    """

    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(self.HTML_ESTATICO.encode('utf-8'))

        elif self.path == "/saludo":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            data_respuesta = {"msg": "Hola"}
            self.wfile.write(json.dumps(data_respuesta).encode('utf-8'))
        
        # Manejo de rutas no existentes [cite: 160]
        else:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Ruta no encontrada")

if __name__ == "__main__":
    direccion_servidor = ("localhost", 8000)
    server = HTTPServer(direccion_servidor, MiHandler)
    
    print(f"SERVIDOR HTTP INICIADO en http://{direccion_servidor[0]}:{direccion_servidor[1]}")
    print("Presione Ctrl+C para detener el proceso.")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor finalizado.")
        server.server_close()