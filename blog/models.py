from django.db import models
from django.contrib.auth.models import User

# Модель категории
class Category(models.Model):
    name = models.CharField(max_length=100)  # название категории

    def __str__(self):
        return self.name

# Модель поста
class Post(models.Model):
    title = models.CharField(max_length=200)  # заголовок поста
    content = models.TextField()  # текст поста
    author = models.ForeignKey(User, on_delete=models.CASCADE)  # автор (связан с пользователем)
    categories = models.ManyToManyField(Category)  # категории поста
    created_at = models.DateTimeField(auto_now_add=True)  # дата создания

    def __str__(self):
        return self.title
