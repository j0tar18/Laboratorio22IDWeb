"""4. Usando la API de PokéAPI, listar los primeros 10 Pokémon (solo sus nombres)"""

import requests

print("=== EJERCICIO 04 ===")

url = "https://pokeapi.co/api/v2/pokemon"

params = {
    "limit": 10,
    "offset": 0
}

try:
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        
        resultados = data.get('results', [])
        total = data.get('count', 0)
        
        print(f"\nTotal de Pokémon disponibles: {total}")
        print(f"Mostrando los primeros {len(resultados)} Pokémon:")
        
        for i, pokemon in enumerate(resultados, 1):
            nombre = pokemon.get('name', 'Desconocido')
            url_detalle = pokemon.get('url', 'No disponible')
            print(f"{i}. {nombre.capitalize()}")

    else:
        print(f"\nError: Código de estado {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"\nError al realizar la petición: {e}")
    