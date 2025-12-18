"""7. Crear una aplicación WSGI con dos rutas:
    / → devuelve “Inicio”
    /saludo → devuelve “Hola mundo desde WSGI”
    Cualquier otra → 404"""

from wsgiref.simple_server import make_server

def app(environ, start_response):
    path = environ.get("PATH_INFO")

    if path == "/":
        start_response("200 OK", [("Content-Type", "text/plain; charset=utf-8")])
        return [b"Inicio"]
    
    elif path == "/saludo":
        start_response("200 OK", [("Content-Type", "text/plain; charset=utf-8")])
        return [b"Hola mundo desde WSGI"]
    
    else:
        start_response("404 Not Found", [("Content-Type", "text/plain; charset=utf-8")])
        return [b"Error 404: Pagina no encontrada"]

if __name__ == "__main__":
    server = make_server("localhost", 8000, app)
    print("Servidor WSGI ejecutandose en http://localhost:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
