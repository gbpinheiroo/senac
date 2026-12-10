
from django.urls import path
from . import views

app_name="alunos"

urlpatterns = [
    path('',views.inicio, name="inicio"),
    path('cursos/',views.cursos,name= "cursos"),
    path('sobre/', views.sobre, name="sobre"),
    path('painel/cursos/',views.painel_cursos,
         name='painel_cursos'),
    path('painel/cursos/novo/',views.curso_criar, name='curso_criar'),
    path('painel/cursos/<int:pk>/editar/',views.curso_editar, name='curso_editar'),
    path('painel/cursos/<int:pk>/deletar/',views.curso_deletar, name='curso_deletar'),
    path('cursos/<int:curso_id>/',views.detalhe_curso,name="detalhe_curso"),
    path('contas/cadastro/',views.cadastrar_aluno,name="cadastro_aluno"),
    path("turmas/<int:turma_id>/matricular/",views.matricular,name="matricular"),
    path("minhas-matriculas/", views.minhas_matriculas,name="minhas_matriculas"),
    path("demo-cookie/", views.demonstrar_cookie,name="demonstrar_cookie"),
]