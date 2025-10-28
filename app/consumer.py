import pika
import json
import time

# Esperar RabbitMQ iniciar
time.sleep(5)

connection = pika.BlockingConnection(pika.ConnectionParameters(host='rabbitmq'))
channel = connection.channel()
channel.queue_declare(queue='mensagens')

def callback(ch, method, properties, body):
    data = json.loads(body)
    print(f"📩 Recebido: {data['nome']} diz '{data['texto']}'")

channel.basic_consume(queue='mensagens', on_message_callback=callback, auto_ack=True)

print("👂 Aguardando mensagens...")
channel.start_consuming()
