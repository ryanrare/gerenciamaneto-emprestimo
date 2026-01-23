from rest_framework import serializers
from emprestimos.models import Pagamento

class PagamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pagamento
        fields = ["id", "emprestimo", "data_pagamento", "valor_pago"]
        read_only_fields = ["id"]
