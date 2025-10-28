
```markdown
# 🐳 Projeto FastAPI + RabbitMQ com Docker Compose

Este projeto demonstra como configurar um ambiente com **FastAPI** (aplicação principal) e **RabbitMQ** (sistema de mensageria), utilizando **Docker Compose**.  
A aplicação envia mensagens para uma fila e um consumidor separado lê e exibe essas mensagens no terminal.

---

## 🧱 Estrutura do Projeto

```

projeto-mensageria/
│
├── docker-compose.yml
└── app/
├── Dockerfile
├── main.py
├── consumer.py
├── requirements.txt

````

---

## 🚀 O que o projeto faz

### 1️⃣ FastAPI (Produtor)
- Cria um endpoint REST `POST /enviar`
- Recebe um JSON com uma mensagem (exemplo: nome e texto)
- Envia essa mensagem para uma **fila** no **RabbitMQ**

### 2️⃣ RabbitMQ (Mensageria)
- Sistema responsável por armazenar e distribuir mensagens entre serviços

### 3️⃣ Consumidor
- Lê as mensagens da fila RabbitMQ
- Exibe no terminal o conteúdo recebido

---

## 🧰 Tecnologias utilizadas

- **FastAPI** → Framework web Python
- **RabbitMQ** → Sistema de mensageria
- **Docker Compose** → Gerencia os containers
- **Python 3.11** → Linguagem principal

---

## ⚙️ Como executar o projeto

1. Clone este repositório ou baixe os arquivos.

2. No terminal, vá até a pasta do projeto:
   ```bash
   cd projeto-mensageria
````

3. Suba os containers com o Docker Compose:

   ```bash
   docker compose up --build
   ```

   Isso vai:

   * Criar o container do **FastAPI**
   * Criar o container do **RabbitMQ**
   * Criar o container do **consumidor**

4. Após a inicialização:

   * Acesse o painel do RabbitMQ em:
     👉 [http://localhost:15672](http://localhost:15672)
     Usuário padrão: `guest`
     Senha: `guest`

   * Acesse a documentação interativa da API FastAPI em:
     👉 [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 💬 Enviando uma mensagem

Você pode enviar uma mensagem de duas formas:

### 🔹 Usando o Swagger (interface do FastAPI)

1. Vá até [http://localhost:8000/docs](http://localhost:8000/docs)
2. Clique em **POST /enviar**
3. Clique em **Try it out**
4. Envie um JSON, por exemplo:

```json
{
  "nome": "Jeferson",
  "texto": "Mensagem Ola mundo"
}
```

---

### 🔹 Usando PowerShell (linha de comando do Windows)

Você também pode enviar a mensagem com este comando:

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/enviar" `
  -Method POST `
  -Headers @{ "Content-Type" = "application/json" } `
  -Body '{"nome":"Jeferson", "texto":"Mensagem Ola mundo"}'
```

🧠 **O que este comando faz:**

* `Invoke-RestMethod` → envia uma requisição HTTP no PowerShell
* `-Uri` → define o endereço da API
* `-Method POST` → envia dados para o servidor
* `-Headers` → define o tipo de conteúdo (JSON)
* `-Body` → corpo da mensagem a ser enviada

Assim, a mensagem `"Mensagem Ola mundo"` será enviada para o FastAPI, que a repassará à fila do RabbitMQ.

---

## 📩 Saída esperada (Consumidor)

No terminal do container **consumer**, você verá algo como:

```
👂 Aguardando mensagens...
📩 Recebido: Jeferson diz 'Mensagem Ola mundo'
```

---

## 🧹 Parar os containers

Para encerrar a execução dos containers:

```bash
docker compose down
```

---

## 🧾 Resumo

| Serviço         | Porta | Função                         |
| --------------- | ----- | ------------------------------ |
| FastAPI         | 8000  | API principal                  |
| RabbitMQ        | 5672  | Comunicação interna            |
| Painel RabbitMQ | 15672 | Interface web de administração |
| Consumidor      | -     | Exibe as mensagens recebidas   |

---

## 👨‍💻 Autor

Projeto criado para fins educacionais.
Exemplo funcional de mensageria com **FastAPI + RabbitMQ** usando **Docker Compose**.

```

---

https://github.com/jeferson350Z/Mensageria-.git