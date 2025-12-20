from wsgiref.simple_server import make_server
from app import application

PORT = 8000

with make_server("", PORT, application) as server:
    print(f"Servidor WSGI ejecutándose en http://localhost:{PORT}")
    server.serve_forever()
