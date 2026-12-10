from typing import Any
from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand

class Command(BaseCommand): 
    help = "Cria o grupo Diretor e vincula as permissões de Curso"

    def handle(self, *args: Any, **options: Any) :
        # criando ou pegando o grupo salvo no banco de dados
        grupo,criado =  Group.objects.get_or_create(name ="Diretor")
# buscando e pegando as permissoes da tabela curso do aplicativo alunos
        permissoes = Permission.objects.filter(
            content_type__app_label = "alunos",
            codename__in =[
                "view_curso",
                "add_curso",
                "change_curso",
                "delete_curso"
            ]
        )

# associando as permissao ao grupo criado
        grupo.permissions.set(permissoes)

        acao = "criado"
        if  not criado:
           acao ="atualizado" 
        self.stdout.write(
            self.style.SUCCESS(
                f'Grupo Diretor {acao} com {permissoes.count()} permissões'
            )
        )
        # python manage.py configurar_grupo_diretor  <- codigo do terminal







        