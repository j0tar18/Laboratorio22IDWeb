"""3. Hacer una petición GET a https://httpbin.org/get y mostrar: IP, headers y args"""

import requests

print("=== EJERCICIO 03 ===")

url = "https://httpbin.org/get"

try:
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        
        print("\nIP DEL CLIENTE:")
        print(f"Origen: {data.get('origin', 'No disponible')}")
        
        print("\n\nHEADERS:")
        headers = data.get('headers', {})
        for clave, valor in headers.items():
            print(f"{clave}: {valor}")
        
        print("\n\nARGS:")
        args = data.get('args', {})

        if args:
            for clave, valor in args.items():
                print(f"{clave}: {valor}")
        else:
            print("No se enviaron argumentos en la URL")
    else:
        print(f"\nError: Código de estado {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"\nError al realizar la petición: {e}")
