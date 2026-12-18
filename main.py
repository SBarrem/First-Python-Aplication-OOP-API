
from fastapi import FastAPI, Query
import requests

app = FastAPI()

@app.get("/api/hello")
def hello_world():
    '''
    Endpoint que retorna uma mensagem de saudação.
    '''
    return {"Hello": "World"}


@app.get("/api/restaurantes/")
def get_restaurantes(restaurante: str = Query(None)):
    '''
    Endpoint que retorna os dados dos restaurantes.
    Se o parâmetro 'restaurante' for fornecido, retorna apenas os dados do restaurante
    '''
    url = "https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json"
    response = requests.get(url)

    if response.status_code == 200:
        dados_json = response.json()

        if restaurante:
            dados_restaurante = []

            for item in dados_json:
                if item["Company"] == restaurante:
                    dados_restaurante.append({
                        "item": item["Item"],
                        "price": item["price"],
                        "description": item["description"]
                    })

            return {
                "Restaurante": restaurante,
                "Cardapio": dados_restaurante
            }

        return {"Dados": dados_json}

    return {
        "Erro": "Erro ao fazer a requisição",
        "Status Code": response.status_code
    }
