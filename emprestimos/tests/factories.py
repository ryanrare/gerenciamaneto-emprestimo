import pytest
from django.contrib.auth import get_user_model
from emprestimos.models import Emprestimo

User = get_user_model()

@pytest.fixture
def usuario(db):
    return User.objects.create_user(username="ryan", email="ryan.holllmes@gmail.com", password="ryanryan")

@pytest.fixture
def outro_usuario(db):
    return User.objects.create_user(username="maria", email="maria@example.com", password="123456")

@pytest.fixture
def emprestimo(usuario):
    return Emprestimo.objects.create(
        usuario=usuario,
        valor_nominal=1000.00,
        taxa_juros_mensal=10.0,
        banco="Banco Central",
        cliente="Ryan Holmes",
        endereco_ip="127.0.0.1"
    )
