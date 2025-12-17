import requests

url = "https://pokeapi.co/api/v2/pokemon"
params = {
    "limit": 10,
    "offset": 0
}

respuesta = requests.get(url, params=params)

if respuesta.status_code == 200:
    data = respuesta.json()
    print("Primeros 10 Pokémon:")
    for pokemon in data["results"]:
        print(pokemon["name"])
        
else:
    print("Error en la petición:", respuesta.status_code)