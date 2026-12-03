
from django.urls import path
from . import views

app_name="alunos"

urlpatterns = [
    path('',views.inicio, name="inicio"),
    path('cursos/',views.cursos,name= "cursos"),
    path('sobre/', views.sobre, name="sobre"),
    path('painel/cursos/',views.painel_cursos,name='painel_cursos'),
    path('painel/curso/novo/',views.curso_criar, name='curso_criar'),
    path('painel/curso/<int:pk>/editar/',views.curso_editar, name='curso_editar'),
    path('painel/curso/<int:pk>/deletar/',views.curso_deletar, name='curso_deletar'),
    path('cursos/<int:curso_id>/',views.detalhe_curso, name='detalhe_curso')
]

