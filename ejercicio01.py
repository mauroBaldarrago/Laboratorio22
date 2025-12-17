import requests

url = "https://httpbin.org/get"

respuesta = requests.get(url)

data = respuesta.json()

print("IP:")
print(data["origin"])

print("\nHeaders:")
for clave, valor in data["headers"].items():
    print(f"{clave}: {valor}")

print("\nArgs:")
print(data["args"])