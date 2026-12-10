from django.db import models

from django.contrib.auth.models import User
# Create your models here.

# criando a tabela no banco de dados e 
# informando o django qual tipo de dados que 
# serao armazenados e como validar esses 
# dados
class Curso(models.Model):
    # texto curto
    titulo= models.CharField(max_length=100)
    # texto longo
    descricao=models.TextField()
    # inteiro positivo
    carga_horaria= models.PositiveIntegerField()
    vagas= models.PositiveIntegerField()
    #  texto c om  oppcoes
    # definindo as opcoes de valores do campo
    STATUS_CHOICES =[("planejado","Planejado"),
                     ("inscricoes","Inscrições abertas"),
                     ("ativo","Ativo"),
                     ("encerrado","Encerrado")
                    ] 
    status = models.CharField(max_length =20,
                              choices = STATUS_CHOICES,
                              default = "planejado"
                            )
    # valor de data 
    data_inicio = models.DateField()

    nivel = models.CharField(max_length =20,
                             default= "iniciante"
               
                             )
    
    imagem = models.ImageField(upload_to="curso",
                               blank=True)

    def __str__(self):
        # ela reescreve o  objeto para 
        # a forma de texto/string
        return self.titulo
    



class Turma (models.Model):
    STATUS_CHOICES = [
        ("planejada","Planejada"),
        ("aberta","Aberta"),
        ("encerrada", "Encerrada")
    ]
  # chave estrangeira que conecta uma entidade a outra
    curso = models.ForeignKey(
        Curso,
        on_delete = models.CASCADE,
        related_name="turmas"
    )

    data_inicio=models.DateField()
    horario = models.TimeField()
    vagas = models.PositiveIntegerField()
    status = models.CharField(
        max_length=20,
        choices = STATUS_CHOICES,
        default="planejada"
    )

    def __str__ (self):
        return f'{self.curso.titulo}' 
    

class Matricula(models.Model):
    STATUS_CHOICES = [
        ("ativa", "Ativa"),
        ("cancelada", "Cancelada")
    ]

    aluno = models.ForeignKey(
        User,
        on_delete = models.CASCADE,
        related_name = "matriculas"
    )

    turma = models.ForeignKey(
        Turma,
        on_delete = models.CASCADE,
        related_name = "matriculas"
    )

    data_matricula = models.DateTimeField(
        auto_now_add = True
    )

    status = models.CharField(
        max_length = 20,
        choices = STATUS_CHOICES,
        default = "ativa"
    )

    class Meta: 
        # add restricoes de valores unicos no nosso banco de dados
        # aluno e turma nao podem ser dados repetidos
        constraints = [
            models.UniqueConstraint(
                fields=["aluno","turma"], 
                name="matricula_unica_aluno_turma"
            )
        ]

    def __str__(self):
        return f"{self.aluno.username} - {self.turma}"