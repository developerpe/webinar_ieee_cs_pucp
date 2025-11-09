"""URLConf de la aplicación 'posts'."""

from django.urls import path

from .views import (
    login_view,
    logout_view,
    post_create,
    post_delete,
    post_edit,
    post_list,
    post_detail,
)


app_name = "posts"

urlpatterns = [
    path("", post_list, name="post_list"),
    path("posts/<int:pk>/", post_detail, name="post_detail"),
    path("posts/nuevo/", post_create, name="post_create"),
    path("posts/<int:pk>/editar/", post_edit, name="post_edit"),
    path("posts/<int:pk>/eliminar/", post_delete, name="post_delete"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
]
