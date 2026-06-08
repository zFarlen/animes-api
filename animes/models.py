from django.db import models


class Anime(models.Model):
    GENERO_CHOICES = [
        ('acao', 'Ação'),
        ('aventura', 'Aventura'),
        ('comedia', 'Comédia'),
        ('drama', 'Drama'),
        ('fantasia', 'Fantasia'),
        ('romance', 'Romance'),
        ('terror', 'Terror'),
        ('ficcao', 'Ficção Científica'),
        ('esporte', 'Esporte'),
        ('outro', 'Outro'),
    ]

    STATUS_CHOICES = [
        ('em_exibicao', 'Em exibição'),
        ('finalizado', 'Finalizado'),
        ('cancelado', 'Cancelado'),
        ('anunciado', 'Anunciado'),
    ]

    titulo = models.CharField(max_length=200)
    estudio = models.CharField(max_length=100)
    genero = models.CharField(max_length=20, choices=GENERO_CHOICES, default='outro')
    episodios = models.IntegerField()
    ano = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='finalizado')
    nota = models.DecimalField(max_digits=3, decimal_places=1)
    cadastrado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['titulo']

    def __str__(self):
        return self.titulo
