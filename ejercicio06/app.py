import json

libros = []
contador_id = 1


def application(environ, start_response):
    global contador_id

    method = environ["REQUEST_METHOD"]
    path = environ["PATH_INFO"]

    if path == "/libros" and method == "GET":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(libros).encode("utf-8")]

    if path == "/libros" and method == "POST":
        try:
            size = int(environ.get("CONTENT_LENGTH", 0))
            body = environ["wsgi.input"].read(size)
            data = json.loads(body)

            nuevo_libro = {
                "id": contador_id,
                "titulo": data["titulo"],
                "autor": data["autor"],
                "anio": data["anio"]
            }

            libros.append(nuevo_libro)
            contador_id += 1

            start_response("201 Created", [("Content-Type", "application/json")])
            return [json.dumps(nuevo_libro).encode("utf-8")]

        except Exception:
            start_response("400 Bad Request", [])
            return [b"JSON invalido"]

    if path.startswith("/libros/") and method == "GET":
        try:
            libro_id = int(path.split("/")[-1])

            for libro in libros:
                if libro["id"] == libro_id:
                    start_response("200 OK", [("Content-Type", "application/json")])
                    return [json.dumps(libro).encode("utf-8")]

            start_response("404 Not Found", [])
            return [b"Libro no encontrado"]

        except ValueError:
            start_response("400 Bad Request", [])
            return [b"ID invalido"]
        
    start_response("404 Not Found", [])
    return [b"Ruta no encontrada"]
