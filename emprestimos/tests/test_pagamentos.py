import pytest
from datetime import date
from rest_framework.test import APIClient
from emprestimos.models import Pagamento
from emprestimos.services.calculo_saldo_devedor import calcular_saldo_devedor


@pytest.mark.django_db
def test_usuario_nao_pode_pagar_emprestimo_de_outro(outro_usuario, emprestimo):
    client = APIClient()
    client.force_authenticate(user=outro_usuario)

    response = client.post("/api/pagamentos/", {
        "emprestimo": str(emprestimo.id),
        "data_pagamento": str(date.today()),
        "valor_pago": "100.00"
    }, format="json")

    assert response.status_code == 403
    assert Pagamento.objects.count() == 0


@pytest.mark.django_db
def test_valor_pago_eh_obrigatorio(usuario, emprestimo):
    client = APIClient()
    client.force_authenticate(user=usuario)

    response = client.post("/api/pagamentos/", {
        "emprestimo": str(emprestimo.id),
        "data_pagamento": str(date.today())
    }, format="json")

    assert response.status_code == 400
    assert "valor_pago" in response.data


@pytest.mark.django_db
def test_pagamento_reduz_saldo(usuario, emprestimo):
    client = APIClient()
    client.force_authenticate(user=usuario)

    saldo_antes = float(calcular_saldo_devedor(emprestimo))

    response = client.post("/api/pagamentos/", {
        "emprestimo": str(emprestimo.id),
        "data_pagamento": str(date.today()),
        "valor_pago": "300.00"
    }, format="json")

    assert response.status_code == 201

    emprestimo.refresh_from_db()
    saldo_depois = float(calcular_saldo_devedor(emprestimo))

    assert saldo_depois < saldo_antes
