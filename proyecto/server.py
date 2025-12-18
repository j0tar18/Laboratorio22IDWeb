import json
import os
import mimetypes
from wsgiref.simple_server import make_server

STATIC_DIR = "static"

equipos = [
    {"id": 1, "nombre": "Real Madrid", "ciudad": "Madrid", "nivelAtaque": 10, "nivelDefensa": 9},
    {"id": 2, "nombre": "Barcelona", "ciudad": "Barcelona", "nivelAtaque": 9, "nivelDefensa": 8},
    {"id": 3, "nombre": "Melgar", "ciudad": "Arequipa", "nivelAtaque": 5, "nivelDefensa": 4}
]

def servir_estatico(path):
    filename = path.lstrip("/")
    full_path = os.path.join(STATIC_DIR, filename.replace("static/", ""))
    
    if not os.path.isfile(full_path):
        return None, None
        
    content_type, _ = mimetypes.guess_type(full_path)
    if content_type is None:
        content_type = "application/octet-stream"
        
    with open(full_path, "rb") as f:
        return f.read(), content_type

def app(environ, start_response):
    method = environ.get("REQUEST_METHOD")
    path = environ.get("PATH_INFO")

    if path.startswith("/static/"):
        content, content_type = servir_estatico(path)
        if content:
            start_response("200 OK", [("Content-Type", content_type)])
            return [content]
        else:
            start_response("404 Not Found", [("Content-Type", "text/plain")])
            return [b"Archivo no encontrado"]

    if method == "GET" and path == "/":
        content, content_type = servir_estatico("/static/index.html")
        if content:
            start_response("200 OK", [("Content-Type", content_type)])
            return [content]
        
    if method == "GET" and path == "/equipos":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(equipos).encode("utf-8")]

    if method == "POST" and path == "/equipos":
        try:
            size = int(environ.get("CONTENT_LENGTH", 0))
            body = environ["wsgi.input"].read(size).decode("utf-8")
            data = json.loads(body)
            
            nuevo_id = equipos[-1]["id"] + 1 if equipos else 1
            nuevo_equipo = {
                "id": nuevo_id,
                "nombre": data.get("nombre"),
                "ciudad": data.get("ciudad"),
                "nivelAtaque": data.get("nivelAtaque"),
                "nivelDefensa": data.get("nivelDefensa")
            }
            equipos.append(nuevo_equipo)
            
            start_response("201 Created", [("Content-Type", "application/json")])
            return [json.dumps(nuevo_equipo).encode("utf-8")]
        except:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"Error en los datos enviados"]

    if method == "GET" and path.startswith("/equipos/"):
        try:
            id_buscado = int(path.split("/")[-1])
            for equipo in equipos:
                if equipo["id"] == id_buscado:
                    start_response("200 OK", [("Content-Type", "application/json")])
                    return [json.dumps(equipo).encode("utf-8")]
            
            start_response("404 Not Found", [("Content-Type", "text/plain")])
            return [b"Equipo no encontrado"]
        except:
            pass

    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Ruta no encontrada"]

if __name__ == "__main__":
    server = make_server("localhost", 8000, app)
    print("Servidor WSGI (Ejercicio 09) corriendo en http://localhost:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
