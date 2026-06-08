from django.contrib import admin
from .models import Anime


@admin.register(Anime)
class AnimeAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'estudio', 'genero', 'episodios', 'ano', 'status', 'nota')
    list_filter = ('genero', 'status')
    search_fields = ('titulo', 'estudio')
