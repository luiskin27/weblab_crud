from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Category, Post

# ------------------- КАТЕГОРИИ -------------------
class CategoryListView(ListView):
    model = Category
    template_name = "blog/category_list.html"

class CategoryCreateView(CreateView):
    model = Category
    fields = ['name']
    template_name = "blog/category_form.html"
    success_url = reverse_lazy('category-list')

class CategoryUpdateView(UpdateView):
    model = Category
    fields = ['name']
    template_name = "blog/category_form.html"
    success_url = reverse_lazy('category-list')

class CategoryDeleteView(DeleteView):
    model = Category
    template_name = "blog/category_confirm_delete.html"
    success_url = reverse_lazy('category-list')


# ------------------- ПОСТЫ -------------------
class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"

class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"

class PostCreateView(CreateView):
    model = Post
    fields = ['title', 'content', 'author', 'categories']
    template_name = "blog/post_form.html"
    success_url = reverse_lazy('post-list')

class PostUpdateView(UpdateView):
    model = Post
    fields = ['title', 'content', 'author', 'categories']
    template_name = "blog/post_form.html"
    success_url = reverse_lazy('post-list')

class PostDeleteView(DeleteView):
    model = Post
    template_name = "blog/post_confirm_delete.html"
    success_url = reverse_lazy('post-list')
