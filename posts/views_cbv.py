"""Vistas basadas en clases (CBV) para la aplicación 'posts'.

Estas vistas replican la funcionalidad de las vistas basadas en funciones
para poder comparar ambas implementaciones en el webinar.
"""

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import PostForm
from .models import Post


class PostListView(ListView):
    """
    Lista de posts usando ListView.

    - Obtiene todos los posts y los renderiza en una plantilla.
    - Es pública, no requiere autenticación.
    """

    model = Post
    queryset = Post.objects.select_related("author").all()
    template_name = "posts_cbv/post_list.html"
    context_object_name = "posts"


class PostDetailView(DetailView):
    """
    Detalle de un post usando DetailView.

    - Es pública: no requiere autenticación.
    - Muestra el contenido completo del post.
    """

    model = Post
    queryset = Post.objects.select_related("author")
    template_name = "posts_cbv/post_detail.html"
    context_object_name = "post"


class PostCreateView(LoginRequiredMixin, CreateView):
    """
    Creación de posts usando CreateView.

    - Requiere autenticación (LoginRequiredMixin).
    - Asigna el autor automáticamente desde el usuario autenticado.
    - Muestra mensajes de éxito/errores y redirige al listado CBV.
    """

    form_class = PostForm
    template_name = "posts_cbv/post_form.html"
    success_url = reverse_lazy("posts_cbv:post_list")
    # Redirección a login propio de CBV si no autenticado
    login_url = reverse_lazy("posts_cbv:login")

    def form_valid(self, form):
        # Asignamos el autor desde el usuario autenticado
        form.instance.author = self.request.user
        response = super().form_valid(form)
        messages.success(self.request, "Post creado correctamente (CBV).")
        return response

    def form_invalid(self, form):
        messages.error(self.request, "Por favor, corrige los errores del formulario.")
        return super().form_invalid(form)


class AuthLoginView(LoginView):
    """
    Inicio de sesión usando LoginView.

    - Si ya está autenticado, redirige al listado CBV.
    - Usa el template de login específico para CBV.
    """

    template_name = "posts_cbv/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        # Redirigimos a la lista CBV tras login
        return reverse_lazy("posts_cbv:post_list")


class AuthLogoutView(LogoutView):
    """
    Cierre de sesión usando LogoutView.

    - Tras cerrar sesión, redirige al listado CBV.
    """

    next_page = reverse_lazy("posts_cbv:post_list")


class PostUpdateView(LoginRequiredMixin, UpdateView):
    """
    Edición de posts usando UpdateView.

    - Restringe el queryset a posts del usuario autenticado.
    - Usa un template específico de edición para CBV.
    - Muestra mensajes y redirige al listado CBV.
    """

    model = Post
    form_class = PostForm
    template_name = "posts_cbv/post_form_edit.html"
    success_url = reverse_lazy("posts_cbv:post_list")
    login_url = reverse_lazy("posts_cbv:login")

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, "Post actualizado correctamente (CBV).")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Por favor, corrige los errores del formulario.")
        return super().form_invalid(form)


class PostDeleteView(LoginRequiredMixin, DeleteView):
    """
    Eliminación de posts usando DeleteView con confirmación.

    - Restringe el queryset a posts del usuario autenticado.
    - Redirige al listado tras eliminar y muestra un mensaje.
    """

    model = Post
    template_name = "posts_cbv/post_confirm_delete.html"
    success_url = reverse_lazy("posts_cbv:post_list")
    login_url = reverse_lazy("posts_cbv:login")

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Post eliminado correctamente (CBV).")
        return super().delete(request, *args, **kwargs)
