from django import forms
from .models import Autor, Categoria, Post

# Formulario para modelo Autor
class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = '__all__'
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del autor'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@ejemplo.com'}),
        }

# Formulario para modelo Categoria
class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = '__all__'
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la categoría'}),
        }

# Formulario para modelo Post
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = '__all__'
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título del post'}),
            'contenido': forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': 'Contenido...'}),
        }

# Formulario de búsqueda de posts
class BuscarPostForm(forms.Form):
    titulo = forms.CharField(label="Buscar por título", max_length=100,
                             widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título a buscar'}))
