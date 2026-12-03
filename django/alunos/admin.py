from django.contrib import admin
from .models import Curso, Turma

# Register your models here.

#definindo o que sera mostrado
#na tabela para visualização do user
@admin.register(Curso)
#classe que o django se baseara para mostrar os dados
class CursoAdmin(admin.ModelAdmin):
    list_display=(
        "titulo",
        "carga_horaria",
        "vagas",
        "data_inicio",
        "nivel",
        "status",
        "descricao",
    )

@admin.register(Turma)
class TurmaAdmin(admin.ModelAdmin):
    list_display = (
        "curso",
        "data_inicio",
        "horario",
        "vagas",
        "status",
    )

    list_filter = (
        "status",
        "curso",
        "data_inicio"
    )

    search_fields = (
        "curso__titulo",
    )