from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from emprestimos.models import Emprestimo
from emprestimos.serializers.emprestimo import EmprestimoSerializer
from emprestimos.utils.ip_cliente import obter_ip_cliente


class EmprestimoListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        responses={200: EmprestimoSerializer(many=True)},
        operation_description="Lista todos os empréstimos do usuário autenticado"
    )
    def get(self, request):
        emprestimos = (
            Emprestimo.objects
            .filter(usuario=request.user)
            .select_related("usuario")
            .prefetch_related("pagamentos")
        )

        serializer = EmprestimoSerializer(emprestimos, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        request_body=EmprestimoSerializer,
        responses={201: EmprestimoSerializer},
        operation_description="Cria um novo empréstimo",
        operation_summary="Criação de empréstimo",
        manual_parameters=[
            openapi.Parameter(
                "Authorization", openapi.IN_HEADER,
                description="Token JWT: Bearer <token>",
                type=openapi.TYPE_STRING,
                required=True
            )
        ]
    )
    def post(self, request):
        serializer = EmprestimoSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(
            usuario=request.user,
            endereco_ip=obter_ip_cliente(request)
        )
        return Response(serializer.data, status=201)
