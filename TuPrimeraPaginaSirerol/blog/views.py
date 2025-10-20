from django.shortcuts import render, redirect

# Create your views here.

from .models import Autor, Categoria, Post
from .forms import AutorForm, CategoriaForm, PostForm, BuscarPostForm

def home(request):
    return render(request, 'blog/home.html')

def crear_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AutorForm()
    autores = Autor.objects.all()
    return render(request, 'blog/crear_autor.html', {'form': form, 'autores': autores})

def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoriaForm()
    categorias = Categoria.objects.all()
    return render(request, 'blog/crear_categoria.html', {'form': form, 'categorias': categorias})

def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm()
    posts = Post.objects.order_by('-fecha_publicacion')[:10]
    categorias = Categoria.objects.all()
    autores = Autor.objects.all()
    return render(request, 'blog/crear_post.html', {'form': form, 'posts': posts, 'categorias': categorias, 'autores': autores})

def buscar_post(request):
    resultados = []
    if request.method == 'POST':
        form = BuscarPostForm(request.POST)
        if form.is_valid():
            titulo = form.cleaned_data['titulo']
            resultados = Post.objects.filter(titulo__icontains=titulo)
    else:
        form = BuscarPostForm()
    posts = Post.objects.order_by('-fecha_publicacion')[:10]
    return render(request, 'blog/buscar_post.html', {'form': form, 'resultados': resultados, 'posts': posts})
