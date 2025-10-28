from fastapi import FastAPI
from pydantic import BaseModel
import pika
import json

app = FastAPI()

class Mensagem(BaseModel):
    nome: str
    texto: str

def conectar_rabbit():
    connection = pika.BlockingConnection(pika.ConnectionParameters(host='rabbitmq'))
    channel = connection.channel()
    channel.queue_declare(queue='mensagens')
    return connection, channel

@app.post("/enviar")
def enviar_mensagem(mensagem: Mensagem):
    connection, channel = conectar_rabbit()
    body = json.dumps(mensagem.dict())
    channel.basic_publish(exchange='', routing_key='mensagens', body=body)
    connection.close()
    return {"status": "mensagem enviada", "mensagem": mensagem}
