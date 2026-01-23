from decimal import Decimal
from datetime import date

def calcular_saldo_devedor(emprestimo):
    """
    Calcula saldo devedor incluindo:
    - Juros compostos pro-rata dia
    - IOF e seguro
    - Desconta pagamentos feitos
    """
    total_pago = sum(p.valor_pago for p in emprestimo.pagamentos.all())

    # Dias desde a solicitação
    dias = (date.today() - emprestimo.data_solicitacao).days
    juros_mensal = Decimal(emprestimo.taxa_juros_mensal) / Decimal("100")
    juros_diario = (1 + juros_mensal) ** (Decimal(dias) / Decimal("30")) - 1

    saldo = Decimal(emprestimo.valor_nominal) * (1 + juros_diario)
    saldo += Decimal(emprestimo.iof) + Decimal(emprestimo.seguro)
    saldo -= Decimal(total_pago)

    return round(saldo, 2)
