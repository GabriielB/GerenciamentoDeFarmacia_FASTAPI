# API de Gerenciamento de Farmácia

Api REST desenvolvida para gerênciamento de farmâcia (mvp)

## Tecnologias utilizadas

- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pydantic

## Como executar o projeto

### Criar ambiente virtual

Crie a sua venv de acordo com o seu sistema operacional.

### Instalar as dependências

```
pip install -r requirements.txt
```

---

### Executar a API

```
uvicorn app:app --reload
```

---

### Acessar a aplicação

Existem 3 formas para acessar a aplicação:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Endpoints disponíveis

### Cadastrar remédio

**POST** `/cadastrar_remedio`

**Body:**

```
{
  "nome": "alegra",
  "descricao": "anti-alergico",
  "preco": 10,
  "quantidade_estoque": 30
}
```

---

### Listar remédios

**GET** `/buscar_remedios`

---

### Buscar remédio pelo ID

**GET** `/buscar_remedio/{id}`

---

### Deletar remédio

**DELETE** `/deletar_remedio/{id}`

---

## Testando a API

Rode o projeto e acesse via swagger

Para rodar o projeto:
`uvicorn app:app --reload`

Para acessar a rota via swagger:
`http://127.0.0.1:8000/docs`

- Escolha um endpoint
- Clique em **"Try it out"**
- Execute a requisição

---

## Observações

Projeto foi feito para fins acadêmicos como forma de mvp inicial.
