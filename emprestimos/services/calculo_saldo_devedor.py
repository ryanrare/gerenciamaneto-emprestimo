from datetime import date
from decimal import Decimal


def calcular_saldo_devedor(emprestimo):
    """
    Juros compostos pro-rata dia
    Aplica IOF e seguro
    Subtrai pagamentos
    """
    valor = Decimal(emprestimo.valor_nominal)

    # IOF e seguro
    valor += Decimal(emprestimo.iof or 0)
    valor += Decimal(emprestimo.seguro or 0)

    # Dias desde solicitação
    dias = (date.today() - emprestimo.data_solicitacao).days
    if dias < 0:
        dias = 0

    # taxa mensal -> taxa diária composta
    taxa_mensal = Decimal(emprestimo.taxa_juros_mensal) / Decimal(100)
    taxa_diaria = (Decimal(1) + taxa_mensal) ** (Decimal(1) / Decimal(30)) - Decimal(1)

    # aplica juros compostos
    fator = (Decimal(1) + taxa_diaria) ** Decimal(dias)
    valor = valor * fator

    # subtrai pagamentos
    total_pago = sum(
        Decimal(p.valor_pago) for p in emprestimo.pagamentos.all()
    )

    return max(valor - total_pago, Decimal("0.00"))
