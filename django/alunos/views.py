from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import(
    login_required, # obrigatorio para o acessar o login
    permission_required # indica se o user tem permissão para realizar a função
)
from .form import CursoForm
from .models import Curso
# Create your views here.


def inicio(request):
       lista_cursos = [
        {'titulo': 'Python para Web', 'carga_horaria': 40, 'categoria':'TI'},
        {'titulo': 'Django Essencial', 'carga_horaria': 32, 'categoria':'TI'},
        {'titulo': 'Banco de Dados', 'carga_horaria': 24, 'categoria':'TI'},
        {'titulo': 'Folha de Pagamento', 'carga_horaria': 24, 'categoria':''},
    ]
       lista_cursos = Curso.objects.order_by("titulo")
       contexto = {'cursos': lista_cursos}

       return render(request,'alunos/cursos.html',contexto)

def cursos(request):
   lista_cursos = [
        {'titulo': 'Python para Web', 'carga_horaria': 40, 'categoria':'TI'},
        {'titulo': 'Django Essencial', 'carga_horaria': 32, 'categoria':'TI'},
        {'titulo': 'Banco de Dados', 'carga_horaria': 24, 'categoria':'TI'},
        {'titulo': 'Folha de Pagamento', 'carga_horaria': 24, 'categoria':''},
    ]
  
   contexto = {'cursos': lista_cursos}
   
   return render(request, 'alunos/cursos.html', contexto)


def sobre(request):
    return render(request, 'alunos/sobre.html')

@login_required
@permission_required('alunos.view_curso', raise_exception=True)

def painel_cursos(request):
     lista_cursos = Curso.objects.order_by('titulo')

     contexto = {
          'cursos' : lista_cursos,
          'lista_cursos' : lista_cursos.count
     }

     return render(request,
                   'alunos/painel/cursos_dashboard.html',
                   contexto)
# CRIAR CURSOS
@login_required
@permission_required('alunos.add_curso', raise_exception=True)
def curso_criar(request):
    if request.method == 'POST' :
         form = CursoForm(request.POST) 

         if form.is_valid():
              form.save()
              return redirect('alunos:painel_cursos')
    else:
        form = CursoForm()

    contexto = {
        'form': form,
        'titulo_pagina': 'Novo curso'
    }

    return render(request, 'alunos/curso_form.html',contexto)

# EDITAR CURSOS
@login_required
@permission_required('alunos.change_curso', raise_exception=True)
def curso_editar(request, pk):
    curso = get_object_or_404(Curso,pk=pk)
    if request.method == 'POST' :
        form = CursoForm(request.POST, instance=curso) 

        if form.is_valid():
             form.save()
             return redirect('alunos:painel_cursos')
    else:
        form = CursoForm(instance=curso)

    contexto = {
        'form': form,
        'titulo_pagina': 'Editar curso'
    }

    return render(request, 'alunos/curso_form.html',contexto)

# DELETAR CURSOS
@login_required
@permission_required('alunos.delete_curso', raise_exception=True)
def curso_deletar(request, pk):
    curso = get_object_or_404(Curso,pk=pk)

    if request.method == 'POST' :
        curso.delete()
        return redirect('alunos:painel_cursos')


    return render(request, 'alunos/curso_confirmar_exclusao.html')


def detalhe_curso(request, curso_id):
    #busca o curso
    curso = get_object_or_404(Curso, pk = curso_id)
    #busca as turmas do curso e faz um filtro para retornar somente as turmas abertas
    turmas_abertas = curso.turmas.filter(status = "aberta").order_by("data_inicio","horario")

    contexto = {
        "curso" : curso,
        "turmas_abertas" : turmas_abertas,
    }

    return render(request, "alunos/detalhe_curso", contexto)