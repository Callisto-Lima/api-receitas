from django.db import models


class Receita(models.Model):
    nome = models.CharField(max_length=200)
    categoria = models.CharField(max_length=100)
    tempo_preparo = models.IntegerField()
    ingredientes = models.TextField(default="")
    modo_preparo = models.TextField(default="")
    favorita = models.BooleanField(default=False)

    def __str__(self):
        return self.nome
