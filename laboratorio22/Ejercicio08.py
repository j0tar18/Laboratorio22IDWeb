"""8. Implementar un servidor WSGI en Python que gestione un conjunto de libros mediante una API sencilla.
El servidor debe permitir consultar y registrar libros usando rutas HTTP.
a) Listar libros (GET /libros): el servidor debe devolver un JSON con todos los libros almacenados.
[
{ "id": 1, "titulo": "1984", "autor": "George Orwell", "anio": 1949 }
]
b) Registrar un nuevo libro (POST /libros). Debe recibir un JSON con los campos:
titulo, autor, anio. El servidor debe crear el libro y asignar un id incremental automáticamente.
c) Consultar un libro por ID (GET /libros/<id>)
Debe devolver el libro cuyo id coincida con el solicitado. Si el libro no existe, responder con código 404"""

import json
from wsgiref.simple_server import make_server

libros = [
    {"id": 1, "titulo": "1984", "autor": "George Orwell", "anio": 1949}
]

def app(environ, start_response):
    method = environ.get("REQUEST_METHOD")
    path = environ.get("PATH_INFO")

    if method == "GET" and path == "/libros":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(libros).encode("utf-8")]

    elif method == "POST" and path == "/libros":
        try:
            size = int(environ.get("CONTENT_LENGTH", 0))
            body = environ["wsgi.input"].read(size).decode("utf-8")
            data = json.loads(body)
            
            nuevo_id = libros[-1]["id"] + 1 if libros else 1
            nuevo_libro = {
                "id": nuevo_id,
                "titulo": data.get("titulo"),
                "autor": data.get("autor"),
                "anio": data.get("anio")
            }
            libros.append(nuevo_libro)
            
            start_response("201 Created", [("Content-Type", "application/json")])
            return [json.dumps(nuevo_libro).encode("utf-8")]
        except:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"Error procesando datos"]

    elif method == "GET" and path.startswith("/libros/"):
        try:
            id_buscado = int(path.split("/")[-1])
            libro_encontrado = None
            for libro in libros:
                if libro["id"] == id_buscado:
                    libro_encontrado = libro
                    break
            
            if libro_encontrado:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(libro_encontrado).encode("utf-8")]
            else:
                start_response("404 Not Found", [("Content-Type", "text/plain")])
                return [b"Libro no encontrado"]
        except:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"ID invalido"]

    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Ruta no encontrada"]

if __name__ == "__main__":
    server = make_server("localhost", 8000, app)
    print("API de Libros corriendo en http://localhost:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
