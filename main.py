
import requests
from collectors.mercadolibre import MercadoLibreCollector


def main():

    collector = MercadoLibreCollector()

    try:
        categorias = collector.obtener_categorias()

        print("\n=== CATEGORIAS MERCADO LIBRE CHILE ===\n")

        for categoria in categorias:

            print(
                f"{categoria['id']} | "
                f"{categoria['name']}"
            )

        print(f"\nTotal: {len(categorias)} categorias")

    except requests.HTTPError as error:

        print("Error HTTP:", error.response.status_code)
        print(error.response.text)

    except requests.RequestException as error:

        print("Error de conexion:", error)


if __name__ == "__main__":
    main()
