"""Formularios para la aplicación 'posts'."""

from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    """
    Formulario basado en modelo para crear/editar Posts.

    Nota: El campo 'author' no se expone en el formulario, se
    asigna automáticamente desde el usuario autenticado en la vista.
    """

    class Meta:
        model = Post
        fields = ["title", "content"]
        widgets = {
            "title": forms.TextInput(attrs={
                "placeholder": "Título del post",
                "class": "w-full border rounded px-3 py-2",
            }),
            "content": forms.Textarea(attrs={
                "placeholder": "Contenido",
                "rows": 6,
                "class": "w-full border rounded px-3 py-2",
            }),
        }
