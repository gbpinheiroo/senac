from django.contrib import admin

from .models import Curso,Turma, Matricula
# Register your models here.
# 

# definindo  oque será mostrado
#na tabela para visualizacao do user
@admin.register(Curso)
#classe que o django se baseará para mostrar o dados  
class CursoAdmin(admin.ModelAdmin):
    list_display=(
        "titulo",
        "carga_horaria",
        "vagas",
        "data_inicio",
        "nivel",
        "status",
        "descricao"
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

    list_filter = ("status","curso","data_inicio")

    search_fields=("curso__titulo",)


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display  = (
        "aluno",
        "turma",
        "data_matricula",
        "status"
    )

    list_filter = ("status","turma")

    search_fields = ("aluno__username",)



