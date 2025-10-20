from django.contrib import admin

# Register your models here.
from .models import Autor, Categoria, Post

admin.site.register(Autor)
admin.site.register(Categoria)
admin.site.register(Post)