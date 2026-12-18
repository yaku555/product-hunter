
import os
import requests
import secrets
import hashlib
import base64
import webbrowser

from pathlib import Path
from urllib.parse import urlencode, urlparse, parse_qs
from dotenv import load_dotenv, set_key

ENV_PATH = Path(__file__).resolve().parent / ".env"

load_dotenv(ENV_PATH, override=True)

CLIENT_ID = os.getenv("ML_CLIENT_ID")
CLIENT_SECRET = os.getenv("ML_CLIENT_SECRET")
REDIRECT_URI = os.getenv("ML_REDIRECT_URI")

AUTH_URL = "https://auth.mercadolibre.cl/authorization"
TOKEN_URL = "https://api.mercadolibre.com/oauth/token"


def generar_pkce():

    verifier = secrets.token_urlsafe(64)

    challenge = base64.urlsafe_b64encode(
        hashlib.sha256(verifier.encode()).digest()
    ).decode().rstrip("=")

    return verifier, challenge


def autenticar():

    if not all([CLIENT_ID, CLIENT_SECRET, REDIRECT_URI]):
        print("Faltan credenciales en el archivo .env")
        return

    verifier, challenge = generar_pkce()

    state = secrets.token_urlsafe(32)

    parametros = {
        "response_type": "code",
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "state": state,
        "code_challenge": challenge,
        "code_challenge_method": "S256"
    }

    url = f"{AUTH_URL}?{urlencode(parametros)}"

    print("\n=== PRODUCT HUNTER | OAUTH ===")
    print("\nAbriendo Mercado Libre...")

    webbrowser.open(url)

    print("\nAutoriza la aplicacion en el navegador.")
    print("Copia la URL completa de redireccion.")

    callback = input("\nPega la URL aqui: ").strip()

    parsed = urlparse(callback)
    expected = urlparse(REDIRECT_URI)

    if (
        parsed.scheme,
        parsed.netloc,
        parsed.path
    ) != (
        expected.scheme,
        expected.netloc,
        expected.path
    ):
        print("ERROR: Redirect URI incorrecta.")
        return

    query = parse_qs(parsed.query)

    code = query.get("code", [None])[0]
    returned_state = query.get("state", [None])[0]

    if returned_state != state:
        print("ERROR: State invalido.")
        return

    if not code:
        print("ERROR: No se encontro el codigo.")
        return

    payload = {
        "grant_type": "authorization_code",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "code": code,
        "redirect_uri": REDIRECT_URI,
        "code_verifier": verifier
    }

    response = requests.post(
        TOKEN_URL,
        data=payload,
        timeout=30
    )

    if response.status_code != 200:
        print("Error HTTP:", response.status_code)
        print(response.json().get("error", "Error OAuth"))
        return

    tokens = response.json()

    set_key(
        str(ENV_PATH),
        "ML_ACCESS_TOKEN",
        tokens["access_token"]
    )

    if tokens.get("refresh_token"):
        set_key(
            str(ENV_PATH),
            "ML_REFRESH_TOKEN",
            tokens["refresh_token"]
        )

    print("\nAUTENTICACION EXITOSA")
    print("Tokens guardados en .env")
    print("Duracion:", tokens.get("expires_in"), "segundos")


if __name__ == "__main__":
    autenticar()
