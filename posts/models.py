"""Modelos para la aplicación 'posts'."""

from django.contrib.auth import get_user_model
from django.db import models


User = get_user_model()


class Post(models.Model):
    """
    Modelo básico de Post para el blog.

    - title: título del post.
    - content: contenido del post.
    - author: usuario autenticado que crea el post.
    - created_at/updated_at: marcas de tiempo.
    """

    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.title}"
