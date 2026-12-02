from django.urls import path

from . import views

urlpatterns = [
    path("", views.pagina),
    path("api/receitas/", views.receitas),
    path("api/receitas/<int:id>/", views.receita_detalhe),
]
