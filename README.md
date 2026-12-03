# API de Receitas

Projeto Django com API REST para cadastro e gerenciamento de receitas culinárias e página web que consome a API usando `fetch`.

## Como rodar

1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python manage.py migrate`
5. `python manage.py runserver`

Depois, acesse `http://127.0.0.1:8000/` no navegador.

## Banco de dados

O arquivo `db.sqlite3` já está incluído no repositório com o usuário administrador e 4 receitas cadastradas para teste.

## Admin

Acesse `http://127.0.0.1:8000/admin/` com:

Usuário: `admin`
Senha: `admin123`

## Rotas da API

| Método | URL | Descrição | Respostas |
|--------|-----------------------|----------------------|---------------|
| GET | /api/receitas/ | Lista as receitas | 200 |
| POST | /api/receitas/ | Cadastra uma receita | 201, 400 |
| GET | /api/receitas/<id>/ | Busca uma receita | 200, 404 |
| PUT | /api/receitas/<id>/ | Altera uma receita | 200, 400, 404 |
| DELETE | /api/receitas/<id>/ | Exclui uma receita | 204, 404 |

## Organização do código

- `config/` — configurações do projeto Django (`settings.py`, `urls.py`)
- `receitas/models.py` — model `Receita` (`nome`, `categoria`, `tempo_preparo`, `ingredientes`, `modo_preparo`, `favorita`)
- `receitas/admin.py` — registro do model no painel administrativo
- `receitas/views.py` — views da API em JSON e view da página inicial
- `receitas/urls.py` — rotas da página (`/`) e da API (`/api/receitas/`)
- `receitas/templates/receitas/index.html` — interface web com HTML, CSS e JavaScript (`fetch`)
