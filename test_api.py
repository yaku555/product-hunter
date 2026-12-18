
import requests
import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("ML_ACCESS_TOKEN")

if not token:
    print("ERROR: No se encontro el Access Token.")
    exit()

print("Token cargado correctamente.")

headers = {
    "Authorization": f"Bearer {token}"
}

endpoints = {
    "Usuario": "/users/me",
    "Categorias": "/sites/MLC/categories",
    "Tendencias": "/trends/MLC"
}

for nombre, endpoint in endpoints.items():

    response = requests.get(
        f"https://api.mercadolibre.com{endpoint}",
        headers=headers,
        timeout=15
    )

    print(f"\n--- {nombre} ---")
    print("Estado HTTP:", response.status_code)

    if response.status_code == 200:
        print("Conexion exitosa.")
    else:
        print(response.text)
