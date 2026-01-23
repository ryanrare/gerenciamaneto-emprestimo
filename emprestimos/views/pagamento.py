from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from emprestimos.serializers.pagamento import PagamentoSerializer


class PagamentoCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        request_body=PagamentoSerializer,
        responses={
            201: PagamentoSerializer,
            403: "Não autorizado"
        },
        operation_description="Cria um pagamento para um empréstimo do usuário autenticado",
        operation_summary="Criação de pagamento",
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
        serializer = PagamentoSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        emprestimo = (
            serializer.validated_data["emprestimo"]
        )

        if emprestimo.usuario != request.user:
            return Response({"detail": "Não autorizado"}, status=403)

        serializer.save()
        return Response(serializer.data, status=201)
