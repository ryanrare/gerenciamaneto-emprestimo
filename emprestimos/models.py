import uuid
from django.conf import settings
from django.db import models


class Emprestimo(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario = models.ForeignKey("auth.User", on_delete=models.CASCADE, related_name="emprestimos")
    valor_nominal = models.DecimalField(max_digits=12, decimal_places=2)
    taxa_juros_mensal = models.DecimalField(max_digits=5, decimal_places=2)
    banco = models.CharField(max_length=100)
    cliente = models.CharField(max_length=100)
    endereco_ip = models.GenericIPAddressField()
    data_solicitacao = models.DateField(auto_now_add=True)
    
    # Extras
    iof = models.DecimalField(max_digits=5, decimal_places=2, default=0.38)  # porcentagem
    seguro = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)  # valor fixo

    def __str__(self):
        return f"Empréstimo {self.id}"



class Pagamento(models.Model):
    emprestimo = models.ForeignKey(
        Emprestimo,
        related_name="pagamentos",
        on_delete=models.CASCADE
    )
    data_pagamento = models.DateField()
    valor_pago = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"Pagamento {self.valor_pago}"
