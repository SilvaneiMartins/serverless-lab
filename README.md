# Serverless Lab (AWS SAM + Lambda Python + DynamoDB Local)

Boilerplate para estudar **AWS Serverless** com **Python** usando uma arquitetura bem próxima do mundo real:

- **API (SAM local)** simulando **API Gateway**
- **AWS Lambda (Python)** com rotas e validação
- **DynamoDB Local** em **Docker** (persistência local)
- Estrutura por camadas (`routes`, `repositories`, `config`)

> Objetivo: aprender o fluxo Serverless end-to-end com dados mockados e persistência local, mantendo um padrão que dá para levar para produção depois.

---

## Arquitetura

Client (curl/Postman)
-> SAM Local (API Gateway local)
-> Lambda (Python)
-> DynamoDB Local (Docker)
-> Dados persistidos localmente

---

## Requisitos

- **Python 3.11+ / 3.12**
- **Docker + Docker Compose**
- **AWS SAM CLI**
- (Opcional) **AWS CLI** para criar tabela no DynamoDB Local

---

## Estrutura do repositório

```Plaintext
serverless-lab/
template.yaml
docker-compose.yml
env.local.json
scripts/
dynamodb_create_table.sh
src/
requirements.txt
app.py
config.py
routes/
items.py
repositories/
items_repo.py
tests/
test_items.py
```

---

## Setup do ambiente Python (.venv)

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r src/requirements.txt

```

Se bloquear o activate no windows, rode este comando antes:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Linux / MacOS

```bash
python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r src/requirements.txt
```

Subindo o DynamoDB Local (Docker)

```bash
docker compose up -d
```

DynamoDB Local: http://localhost:8000
DynamoDB Local: http://localhost:8001 (Web UI)

Criando a tabela local
Opção A- Usando script (recomendado)

```bash
chmod +x scripts/dynamodb_create_table.sh
./scripts/dynamodb_create_table.sh items
```

Opção B- Manual (AWS CLI)

```bash
export AWS_ACCESS_KEY_ID=test
export AWS_SECRET_ACCESS_KEY=test
export AWS_DEFAULT_REGION=us-east-1

aws dynamodb create-table \
  --table-name items \
  --attribute-definitions AttributeName=pk,AttributeType=S \
  --key-schema AttributeName=pk,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --endpoint-url http://localhost:8000
```

Rodando a API local (SAM)

Importante: o SAM roda em container. Para ele enxergar o serviço dynamodb do Docker Compose,
passe o --docker-network do projeto.

1- Build:

```bash
sam build
```

2- Start API:

```bash
sam local start-api --env-vars env.local.json --docker-network serverless-lab_default
```

API local ficará em:
http://127.0.0.1:3000

Endpoints
Criar item

```bash
curl -X POST http://127.0.0.1:3000/items \
  -H "content-type: application/json" \
  -d '{"name":"Primeiro"}'
```

Listar itens

```bash
curl http://127.0.0.1:3000/items
```

Buscar item por id

```bash
curl http://127.0.0.1:3000/items/<id>
```

Deletar item

```bash
curl -X DELETE http://127.0.0.1:3000/items/<id>
```

---

Modo Mock (sem banco)
Você pode rodar sem DynamoDB usando o repo em memória:
No env.local.json, troque:

```json
"USE_MOCK": "true"
```

Próximos passos (evolução mundo real):

Adicionar SQS + Worker Lambda (processamento assíncrono)
Adicionar DLQ, retries e idempotência
Adicionar testes com pytest + moto
Adicionar autenticação (JWT/Cognito) e rate limit (API Gateway)

Licença

MIT (ou a licença que você preferir).

```yaml
---
Se você quiser, eu também te passo **um `Makefile`/scripts** pra ficar “1 comando sobe tudo” (docker up + create table + sam start) — fica bem SaaS premium pra repo de estudo.
::contentReference[oaicite:0]{index=0}
```

## 👤 Desenvolvedor

Desenvolvido por **Silvanei Martins**

- 💼 [LinkedIn](https://www.linkedin.com/in/silvanei-martins-a5412436)
- 🌐 [Site Pessoal](https://silvaneimartins.com.br/)
- 🐱 [GitHub](https://github.com/Store-Sam-Martins)
- 📧 silvaneimartins_rcc@hotmail.com
- 🎥 [YouTube](https://www.youtube.com/@silvaneimartins2487/featured)
- 🐦 [X (Twitter)](https://x.com/SilvaneiMartins)

<a href="https://github.com/SilvaneiMartins">
    <img
        style="border-radius:50%"
        src="https://github.com/SilvaneiMartins.png"
        width="100px;"
        alt="Silvanei Martins"
    />
    <br />
    <sub>
        <b>Silvanei de Almeida Martins</b>
    </sub>
</a>
     <a href="https://github.com/SilvaneiMartins" title="Silvanei martins" >
 </a>
<br />
🚀 Feito com ❤️ por Silvanei Martins
