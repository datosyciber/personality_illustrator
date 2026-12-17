import os
from dotenv import load_dotenv
import base64
import requests
from security import define_prompt


# API call to Cloudflare AI

load_dotenv()

API_TOKEN = os.getenv("API_TOKEN")
ACCOUNT_ID = os.getenv("ACCOUNT_ID")


def generar_imagen(answer, pregunta_abierta):
    if not API_TOKEN or not ACCOUNT_ID:
        raise ValueError("API_TOKEN y ACCOUNT_ID deben estar definidos en el archivo .env")
    MODELO = "@cf/black-forest-labs/flux-2-klein-4b"
    API_BASE_URL = "https://api.cloudflare.com/client/v4/accounts/" + ACCOUNT_ID + "/ai/run/"
    url = f"{API_BASE_URL}{MODELO}"

    headers = {
        "Authorization": f"Bearer {API_TOKEN}"
    }

    prompt_generado = define_prompt(answer, pregunta_abierta)

    # Cada campo en multipart/form-data se pasa como (None, valor) en 'files'
    
    payload_multipart = {
        "prompt": (None, prompt_generado),
        # Pendiente probar los valores
        # "width": (None, "1024"),
        # "height": (None, "768"),
    }

    response = requests.post(url, headers=headers, files=payload_multipart, timeout=90)
    datos = response.json()

    if response.status_code == 200 and datos.get("success"):
        imagen_b64 = datos["result"]["image"]
        imagen_bytes = base64.b64decode(imagen_b64)
        return imagen_bytes
    else:
        print("Error:", response.status_code, datos)
        return None