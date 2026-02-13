from django.shortcuts import render, redirect, get_object_or_404
from .models import Produto
from .forms import ProdutoForm


# Create your views here.

def criar_produto(request):
    form = ProdutoForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('listar_produtos')

    return render(request, 'app/criar.html', {'form': form}) # render retorna o html

def listar_produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'app/listar.html', {'produtos': produtos})


def editar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)# get_object_or_404 busca o item no banco ou retorna 404
    form = ProdutoForm(request.POST or None, instance=produto)

    if form.is_valid():
        form.save()
        return redirect('listar_produtos')

    return render(request, 'app/editar.html', {'form': form})

def deletar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    produto.delete()
    return redirect('listar_produtos') #redirect manda para outra url



