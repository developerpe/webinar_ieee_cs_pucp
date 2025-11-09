"""Vistas basadas en funciones para la aplicación 'posts'."""

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def post_list(request):
    """
    Vista de listado de posts.

    Obtiene todos los posts y los renderiza en una plantilla.
    Esta vista es pública: no requiere autenticación.
    """

    posts = Post.objects.select_related("author").all()
    return render(request, "posts/post_list.html", {"posts": posts})


def post_detail(request, pk):
    """
    Vista de detalle de un post.

    - Es pública: no requiere autenticación.
    - Muestra el contenido completo del post seleccionado.
    """

    post = get_object_or_404(Post.objects.select_related("author"), pk=pk)
    return render(request, "posts/post_detail.html", {"post": post})


@login_required
def post_create(request):
    """
    Vista para crear un nuevo post.

    - Requiere que el usuario esté autenticado.
    - Asigna automáticamente el autor como el usuario autenticado.
    - Al guardar, redirige al listado con un mensaje de éxito.
    """

    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            # Asignamos el autor desde el usuario autenticado
            post.author = request.user
            post.save()
            messages.success(request, "Post creado correctamente.")
            return redirect("posts:post_list")
        else:
            messages.error(request, "Por favor, corrige los errores del formulario.")
    else:
        form = PostForm()

    return render(request, "posts/post_form.html", {"form": form})


def login_view(request):
    """
    Vista de inicio de sesión sencilla para el webinar.

    - Si ya está autenticado, redirige al listado.
    - En POST intenta autenticar con 'username' y 'password'.
    """

    if request.user.is_authenticated:
        return redirect("posts:post_list")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Has iniciado sesión correctamente.")
            return redirect("posts:post_list")
        messages.error(request, "Credenciales inválidas. Intenta nuevamente.")

    return render(request, "posts/login.html", {})


def logout_view(request):
    """
    Cierra la sesión del usuario y redirige al listado de posts.
    """

    logout(request)
    messages.info(request, "Has cerrado sesión.")
    return redirect("posts:post_list")


@login_required
def post_edit(request, pk):
    """
    Edita un post existente.

    - Requiere autenticación.
    - Solo permite editar al autor del post.
    - En GET muestra el formulario con datos del post.
    - En POST valida y guarda los cambios.
    """

    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        messages.error(request, "No tienes permiso para editar este post.")
        return redirect("posts:post_list")

    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post actualizado correctamente.")
            return redirect("posts:post_list")
        else:
            messages.error(request, "Por favor, corrige los errores del formulario.")
    else:
        form = PostForm(instance=post)

    return render(request, "posts/post_form_edit.html", {"form": form, "post": post})


@login_required
def post_delete(request, pk):
    """
    Elimina un post existente previa confirmación.

    - Requiere autenticación.
    - Solo permite eliminar al autor del post.
    - En GET muestra una página de confirmación.
    - En POST realiza la eliminación y redirige al listado.
    """

    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        messages.error(request, "No tienes permiso para eliminar este post.")
        return redirect("posts:post_list")

    if request.method == "POST":
        post.delete()
        messages.success(request, "Post eliminado correctamente.")
        return redirect("posts:post_list")

    return render(request, "posts/post_confirm_delete.html", {"post": post})