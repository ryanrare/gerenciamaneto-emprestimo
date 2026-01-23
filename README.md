# Gerenciamento de Empréstimos - API

API REST desenvolvida em Django + Django REST Framework para
gerenciamento de empréstimos e pagamentos.

## Funcionalidades

-   Criar empréstimos
-   Listar empréstimos do usuário
-   Registrar pagamentos
-   Calcular saldo devedor com juros compostos pro rata dia
-   Adicionar IOF e seguro
-   Autenticação via JWT
-   Documentação via Swagger

## Tecnologias

-   Python 3.12
-   Django 5
-   Django REST Framework
-   SimpleJWT
-   Pytest
-   drf-spectacular

## Endpoints

### Autenticação

POST /api/token/ POST /api/token/refresh/

### Empréstimos

GET /api/emprestimos/ POST /api/emprestimos/

### Pagamentos

POST /api/pagamentos/

### Documentação

GET /api/swagger/

## Executar

``` bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Testes

``` bash
pytest -v
```

## Autor

Ryan Victor
