
import requests
import os
from dotenv import load_dotenv

load_dotenv()


class MercadoLibreCollector:

    def __init__(self):
        self.base_url = "https://api.mercadolibre.com"
        self.site_id = "MLC"
        self.token = os.getenv("ML_ACCESS_TOKEN")

        self.session = requests.Session()

        if self.token:
            self.session.headers.update({
                "Authorization": f"Bearer {self.token}"
            })

    def get(self, endpoint):

        url = f"{self.base_url}{endpoint}"

        response = self.session.get(
            url,
            timeout=15
        )

        response.raise_for_status()

        return response.json()

    def obtener_categorias(self):

        return self.get(
            f"/sites/{self.site_id}/categories"
        )

    def obtener_tendencias(self):

        return self.get(
            f"/trends/{self.site_id}"
        )

    def obtener_mas_vendidos(self, categoria_id):

        return self.get(
            f"/highlights/{self.site_id}/category/{categoria_id}"
        )
