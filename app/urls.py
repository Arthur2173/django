from django.urls import path
from .views import (
    listar_produtos,
    criar_produto,
    editar_produto,
    deletar_produto
)

urlpatterns = [
    path('', listar_produtos, name='listar_produtos'),
    path('novo/', criar_produto, name='criar_produto'),
    path('editar/<int:id>/', editar_produto, name='editar_produto'),
    path('deletar/<int:id>/', deletar_produto, name='deletar_produto'),
]
