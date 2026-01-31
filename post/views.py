from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Post

# Create your views here.


class PostListView(ListView):
    model = Post
    template_name = 'feed.html'  # Nombre de tu html
    context_object_name = 'posts' # Nombre de la variable en el html
    paginate_by = 10 # Opcional: paginación simple


class PostDetailView(DetailView):
    model = Post
    template_name = 'post_detail.html'
    context_object_name = 'post'