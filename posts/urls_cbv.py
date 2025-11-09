"""URLConf (CBV) de la aplicación 'posts'.

Rutas bajo un namespace separado para comparar con las FBVs.
"""

from django.urls import path

from .views_cbv import (
    AuthLoginView,
    AuthLogoutView,
    PostCreateView,
    PostDeleteView,
    PostDetailView,
    PostListView,
    PostUpdateView,
)


app_name = "posts_cbv"

urlpatterns = [
    path("", PostListView.as_view(), name="post_list"),
    path("posts/<int:pk>/", PostDetailView.as_view(), name="post_detail"),
    path("posts/nuevo/", PostCreateView.as_view(), name="post_create"),
    path("posts/<int:pk>/editar/", PostUpdateView.as_view(), name="post_edit"),
    path("posts/<int:pk>/eliminar/", PostDeleteView.as_view(), name="post_delete"),
    path("login/", AuthLoginView.as_view(), name="login"),
    path("logout/", AuthLogoutView.as_view(), name="logout"),
]