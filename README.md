# API de Animes

API REST para cadastro e gerenciamento de animes, desenvolvida com Django REST Framework.

## Tecnologias

- Python 3.11
- Django 4.2
- Django REST Framework
- SQLite
- Docker

## Rotas disponíveis

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | /api/animes/ | Lista todos os animes |
| POST | /api/animes/ | Cadastra um novo anime |
| GET | /api/animes/{id}/ | Retorna um anime específico |
| PUT | /api/animes/{id}/ | Atualiza um anime completo |
| PATCH | /api/animes/{id}/ | Atualiza campos específicos |
| DELETE | /api/animes/{id}/ | Remove um anime |

## Campos

| Campo | Tipo | Descrição |
|-------|------|-----------|
| titulo | texto | Título do anime |
| estudio | texto | Estúdio responsável |
| genero | texto | acao, aventura, comedia, drama, fantasia, romance, terror, ficcao, esporte, outro |
| episodios | número | Quantidade de episódios |
| ano | número | Ano de lançamento |
| status | texto | em_exibicao, finalizado, cancelado, anunciado |
| nota | decimal | Nota de 0.0 a 10.0 |

## Executar com Docker

```bash
docker pull SEU_USUARIO/animes-api
docker run -p 8000:8000 SEU_USUARIO/animes-api
```

Acesse: http://localhost:8000/api/animes/

## Executar localmente

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Exemplo de requisição

**POST /api/animes/**
```json
{
  "titulo": "Naruto",
  "estudio": "Pierrot",
  "genero": "acao",
  "episodios": 220,
  "ano": 2002,
  "status": "finalizado",
  "nota": 8.4
}
```
