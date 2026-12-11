from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .form import CursoForm, CadastroAlunoForm
from django.contrib.auth import login
from django.contrib.auth.decorators import(
    login_required,
    permission_required
)
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import Turma, Matricula, Curso

    
# login_required ->indica pra o django que tem que ser obrigatorio 
# o login para acessar tal funcao
    # permission_required -> indica pra o django verificar se o user tem permissao 
# para realizar  tal funcao
 
# Create your views here.
from .models import Curso

def inicio(request):
    lista_cursos = Curso.objects.order_by("titulo")

    ultimo_curso_id = request.session.get('ultimo_curso_id')
    
    ultimo_curso = None

    if ultimo_curso_id:
        ultimo_curso = Curso.objects.filter(id=ultimo_curso_id).first()


    contexto = {'cursos': lista_cursos,
                'ultimo_curso':ultimo_curso}

    return render(request,'alunos/inicio.html',contexto)

def cursos(request):
   lista_cursos = Curso.objects.order_by("titulo")
  
   contexto = {'cursos': lista_cursos}
   
   return render(request, 'alunos/cursos.html', contexto)


def sobre(request):
    return render(request, 'alunos/sobre.html')

@login_required
@permission_required("alunos.view_curso", raise_exception=True)
def painel_cursos (request):
    lista_cursos = Curso.objects.order_by('titulo')
    qtd_cursos = lista_cursos.count()

    contexto  = {
        'cursos' : lista_cursos,
        'qtd_curso' : qtd_cursos
 
    }
    return render(request,
                  'alunos/painel/cursos_dashboard.html',
                  contexto)

@login_required
@permission_required("alunos.add_curso", raise_exception=True)
def curso_criar(request):
    if request.method == 'POST' :
        form = CursoForm(request.POST,request.FILES)

        if form.is_valid() :
            form.save()
            return redirect('alunos:painel_cursos')
    else:
        form = CursoForm()
        
    contexto = {
        'form': form,
        'titulo_pagina': 'Novo curso' 
    }

    return render(request,'alunos/curso_form.html', contexto)

@login_required
@permission_required("alunos.change_curso", raise_exception=True)
def curso_editar(request, pk):
    curso = get_object_or_404(Curso,pk=pk)


    if request.method == 'POST' :
        form = CursoForm(request.POST,request.FILES,instance=curso)

        if form.is_valid() :
            form.save()
            return redirect('alunos:painel_cursos')
    else:
        form = CursoForm(instance=curso)
        
    contexto = {
        'form': form,
        'titulo_pagina': 'Editar curso' 
    }

    return render(request,'alunos/curso_form.html', contexto)

@login_required
@permission_required("alunos.delete_curso", raise_exception=True)
def curso_deletar(request,pk):
    curso = get_object_or_404(Curso,pk=pk)

    if request.method == 'POST' :
        curso.delete()
        return redirect('alunos:painel_cursos')
    
    contexto = {
        'curso':curso
    }
    
    return render(request,'alunos/curso_confirmar_exclusao.html', contexto)


def detalhe_curso(request,curso_id): 
    # busca o curso
    curso = get_object_or_404(Curso,pk = curso_id) 
    # busca as turmas do curso e faz um filtro para retorna somente as turmas abertas
    turmas_abertas = curso.turmas.filter(status = "aberta",).order_by("data_inicio","horario")

    request.session["ultimo_curso_id"] = curso.id

    print(f"identificador do curso --->> {request.session['ultimo_curso_id']}")
    
 
    contexto = {
        "curso" : curso,
        "turmas_abertas" : turmas_abertas,
    }

    return render(request,"alunos/detalhe_curso.html", contexto)


def cadastrar_aluno(request):
    if request.user.is_authenticated:
        return redirect("alunos:inicio")
    
    if request.method == "POST":
        form = CadastroAlunoForm(request.POST)

        if form.is_valid():
           user =  form.save()

           login(request, user)
           
           messages.success(request,"Cadastro realizado com sucesso",)

           return redirect("alunos:inicio")
        
    else: 
        form = CadastroAlunoForm()
    
    contexto = {
        'form' : form
    }

    return render(request, "registro/cadastro.html", contexto)



@login_required
@require_POST
def matricular(request,turma_id):
    turma = get_object_or_404(Turma,id=turma_id,status="aberta")

    matricula ,criada = Matricula.objects.get_or_create(
        aluno=request.user,
        turma = turma,
        defaults = {"status":"ativa"}
    )

    if criada:
        messages.success(request, "Matrícula realizada com sucesso!")
    else:
        messages.info(request, "Você já está matriculado nesta turma!")
    
    return redirect("alunos:detalhe_curso",curso_id=turma.curso_id)

@login_required
def minhas_matriculas(request):
    matriculas = (request.user.matriculas
    .select_related("turma__curso")
    .filter(status="ativa")
    .order_by("turma__data_inicio"))

    contexto = {
        "matriculas" : matriculas
    }

    return render(request,"alunos/minhas_matriculas.html", contexto)


def demonstrar_cookie(request):
    cookie_visitou = request.COOKIES.get("visitou_portal")

    primeira_visita = cookie_visitou is None

    contexto = {
        "primeira_visita" : primeira_visita,
        "cookie_visitou" : cookie_visitou,
    }

    response = render(request,"alunos/demo_cookie.html",contexto)

    if primeira_visita:
        response.set_cookie(
            "visitou_portal",
            "sim",
            max_age=300,
            httponly=True,
            samesite="Lax"
        )
    return response