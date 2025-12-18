"""6. Hacer un servidor que reciba un POST con {"a": 5, "b": 3} y devuelva la suma"""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class SumaHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        
        post_data = self.rfile.read(content_length)
        datos = json.loads(post_data.decode('utf-8'))
        
        a = datos.get('a', 0)
        b = datos.get('b', 0)
        suma = a + b
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        
        respuesta = {"resultado": suma}
        self.wfile.write(json.dumps(respuesta).encode('utf-8'))

if __name__ == '__main__':
    server_address = ('localhost', 8000)
    httpd = HTTPServer(server_address, SumaHandler)
    print("Servidor POST corriendo en http://localhost:8000")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido")
        httpd.server_close()