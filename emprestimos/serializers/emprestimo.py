from rest_framework import serializers
from emprestimos.models import Emprestimo
from emprestimos.services.calculo_saldo_devedor import calcular_saldo_devedor

class EmprestimoSerializer(serializers.ModelSerializer):
    saldo_devedor = serializers.SerializerMethodField()

    class Meta:
        model = Emprestimo
        fields = [
            "id",
            "valor_nominal",
            "taxa_juros_mensal",
            "banco",
            "cliente",
            "data_solicitacao",
            "endereco_ip",
            "iof",
            "seguro",
            "saldo_devedor",
        ]
        read_only_fields = ["id", "saldo_devedor", "data_solicitacao", "endereco_ip"]

    def get_saldo_devedor(self, obj):
        return calcular_saldo_devedor(obj)
