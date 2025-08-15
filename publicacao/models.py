from django.db import models

class Artigo(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.CharField(max_length=500)

    def __str__(self):
        return self.titulo
    
class Publicacao(models.Model):
    titulo = models.CharField(max_length=200)
    artigos = models.ManyToManyField(Artigo, related_name='publicacoes')

    def __str__(self):
        return self.publicacao

