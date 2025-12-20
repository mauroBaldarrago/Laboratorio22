from wsgiref.simple_server import make_server
import json
import os
from mimetypes import guess_type

equipos = []
contador_id = 1

BASE_DIR = os.path.dirname(__file__)
STATIC_DIR = os.path.join(BASE_DIR, "static")


def application(environ, start_response):
    global contador_id

    method = environ["REQUEST_METHOD"]
    path = environ["PATH_INFO"]

    if path.startswith("/static/"):
        archivo = path.replace("/static/", "")
        ruta = os.path.join(STATIC_DIR, archivo)

        if os.path.isfile(ruta):
            tipo, _ = guess_type(ruta)
            start_response(
                "200 OK",
                [("Content-Type", tipo or "application/octet-stream")]
            )
            with open(ruta, "rb") as f:
                return [f.read()]

        start_response("404 Not Found", [])
        return [b"Archivo no encontrado"]

    if path == "/equipos" and method == "GET":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(equipos).encode("utf-8")]

    if path == "/equipos" and method == "POST":
        try:
            size = int(environ.get("CONTENT_LENGTH", 0))
            body = environ["wsgi.input"].read(size)
            data = json.loads(body)

            nuevo_equipo = {
                "id": contador_id,
                "nombre": data["nombre"],
                "ciudad": data["ciudad"],
                "nivelAtaque": data["nivelAtaque"],
                "nivelDefensa": data["nivelDefensa"]
            }

            equipos.append(nuevo_equipo)
            contador_id += 1

            start_response("201 Created", [("Content-Type", "application/json")])
            return [json.dumps(nuevo_equipo).encode("utf-8")]

        except Exception:
            start_response("400 Bad Request", [])
            return [b"JSON invalido"]

    if path.startswith("/equipos/") and method == "GET":
        try:
            equipo_id = int(path.split("/")[-1])

            for equipo in equipos:
                if equipo["id"] == equipo_id:
                    start_response("200 OK", [("Content-Type", "application/json")])
                    return [json.dumps(equipo).encode("utf-8")]

            start_response("404 Not Found", [])
            return [b"Equipo no encontrado"]

        except ValueError:
            start_response("400 Bad Request", [])
            return [b"ID invalido"]

    start_response("404 Not Found", [])
    return [b"Ruta no encontrada"]


if __name__ == "__main__":
    PORT = 8000
    with make_server("", PORT, application) as server:
        print(f"Servidor WSGI ejecutándose en http://localhost:{PORT}")
        server.serve_forever()
