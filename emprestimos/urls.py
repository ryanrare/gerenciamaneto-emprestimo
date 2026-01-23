from django.urls import path
from emprestimos.views.emprestimo import EmprestimoListCreateAPIView
from emprestimos.views.pagamento import PagamentoCreateAPIView

urlpatterns = [
    path("emprestimos/", EmprestimoListCreateAPIView.as_view()),
    path("pagamentos/", PagamentoCreateAPIView.as_view()),
]
