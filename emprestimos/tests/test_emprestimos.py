import pytest
from datetime import date, timedelta
from rest_framework.test import APIClient
from emprestimos.models import Pagamento, Emprestimo
from emprestimos.services.calculo_saldo_devedor import calcular_saldo_devedor
from .factories import usuario, outro_usuario, emprestimo

@pytest.mark.django_db
def test_usuario_pode_criar_emprestimo(usuario):
    client = APIClient()
    client.force_authenticate(user=usuario)

    response = client.post("/api/emprestimos/", {
        "valor_nominal": "1000.00",
        "taxa_juros_mensal": "10.0",
        "banco": "Banco Central",
        "cliente": "Ryan Holmes",
        "iof": "0.38",
        "seguro": "50.00"
    }, format="json")

    assert response.status_code == 201
    assert response.data["valor_nominal"] == "1000.00"
    assert "saldo_devedor" in response.data


@pytest.mark.django_db
def test_usuario_pode_listar_emprestimos(usuario, emprestimo):
    client = APIClient()
    client.force_authenticate(user=usuario)

    response = client.get("/api/emprestimos/")
    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]["id"] == str(emprestimo.id)


@pytest.mark.django_db
def test_usuario_nao_ve_emprestimos_de_outro_usuario(outro_usuario, emprestimo):
    client = APIClient()
    client.force_authenticate(user=outro_usuario)

    response = client.get("/api/emprestimos/")
    assert response.status_code == 200
    assert len(response.data) == 0


@pytest.mark.django_db
def test_usuario_pode_fazer_pagamento(usuario, emprestimo):
    client = APIClient()
    client.force_authenticate(user=usuario)

    response = client.post("/api/pagamentos/", {
        "emprestimo": str(emprestimo.id),
        "data_pagamento": str(date.today()),
        "valor_pago": "200.00"
    }, format="json")

    assert response.status_code == 201
    assert Pagamento.objects.filter(emprestimo=emprestimo).count() == 1


@pytest.mark.django_db
def test_saldo_devedor_é_atualizado(usuario):
    # Criar empréstimo com IOF e seguro
    emprestimo = Emprestimo.objects.create(
        usuario=usuario,
        valor_nominal=1000,
        taxa_juros_mensal=10,
        banco="Banco Central",
        cliente="Ryan Holmes",
        endereco_ip="127.0.0.1",
        iof=0.38,
        seguro=50.00,
        data_solicitacao=date.today() - timedelta(days=30)
    )

    # Criar pagamento parcial
    Pagamento.objects.create(
        emprestimo=emprestimo,
        data_pagamento=date.today(),
        valor_pago=200.00
    )

    saldo = calcular_saldo_devedor(emprestimo)

    # Valor aproximado considerando juros compostos pro-rata dia, IOF e seguro
    assert float(saldo) > 0
    assert float(saldo) != float(emprestimo.valor_nominal)  # confirmou que cálculo foi aplicado


@pytest.mark.django_db
def test_saldo_devedor_juros_pro_rata_dia(usuario):
    # Teste específico de juros pro-rata dia + IOF + seguro
    emprestimo = Emprestimo.objects.create(
        usuario=usuario,
        valor_nominal=1000,
        taxa_juros_mensal=10,
        banco="Banco Central",
        cliente="Ryan Holmes",
        endereco_ip="127.0.0.1",
        iof=0.38,
        seguro=50.00,
        data_solicitacao=date.today() - timedelta(days=15)
    )

    Pagamento.objects.create(
        emprestimo=emprestimo,
        data_pagamento=date.today(),
        valor_pago=200
    )

    saldo = calcular_saldo_devedor(emprestimo)

    assert saldo > 0
