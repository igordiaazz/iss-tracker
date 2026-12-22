import requests
import pycountry
import time

def localizar():
    try:
        print("---RASTREAMENTO---")
        print("0. Única vez")
        print("1. Modo Live")
        escolha_user = int(input("Digite um número: "))

        def rastrear():
            print("Localizando...")
            url_coordenadas = "https://api.wheretheiss.at/v1/satellites/25544"
            conexao = requests.get(url=url_coordenadas)
            conexao.raise_for_status()
            dados_coordenadas = conexao.json()



            latitude = dados_coordenadas['latitude']
            longitude = dados_coordenadas['longitude']
            altitude = dados_coordenadas['altitude']
            velocidade = dados_coordenadas['velocity']

            url_codigo = (
                f"https://api.wheretheiss.at/v1/coordinates/{latitude},{longitude}"
            )
            conexao_codigo = requests.get(url=url_codigo)

            conexao_codigo.raise_for_status()

            dados_codigo = conexao_codigo.json()
            codigo_final = dados_codigo['country_code']

            print("---LOCALIZAÇÃO---")
            if codigo_final != "??":
                pais = pycountry.countries.get(alpha_2=codigo_final)
                if pais:
                    print(f"Local: {pais.name}")
                    print(f"Latitude: {latitude}")
                    print(f"Longitude: {longitude}")
                    print(f"Altitude: {altitude:.2f} km")
                    print(f"Velocidade: {velocidade:.2f} km/h")
                else:
                    print(f"Local: N/A")
                    print(f"Latitude: {latitude}")
                    print(f"Longitude: {longitude}")
                    print(f"Altitude: {altitude:.2f} km")
                    print(f"Velocidade: {velocidade:.2f} km/h")
            else:
                print(f"Local: País não identificado ou passando pelo oceano!")
                print(f"Latitude: {latitude}")
                print(f"Longitude: {longitude}")
                print(f"Altitude: {altitude:.2f} km")
                print(f"Velocidade: {velocidade:.2f} km/h")

        if escolha_user == 0:
            rastrear()
        elif escolha_user == 1:
            while True:
                rastrear()
                time.sleep(5)
        else:
            print("Opção inválida!")

    except requests.exceptions.RequestException as erro:
        print(f"Erro na API: {erro}")
    except (ValueError, KeyError) as erro:
        print(f"Erro nos dados: {erro}")


