from fastapi import FastAPI, Query
import requests

app = FastAPI()

@app.get('/api/hello')
def hello_world():
    return {'Hello': 'World!'}

@app.get('/api/restaurantes')
def get_restaurantes(restaurante: str = Query(None, )):
    if restaurante:
        return {'restaurante': restaurante}
    else:
        return {'restaurantes': ['Restaurante A', 'Restaurante B', 'Restaurante C']}



