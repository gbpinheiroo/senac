from django import forms
from django.forms import ModelForm
from django.contrib.auth.forms import AuthenticationForm
from .models import Curso


#Responsavel por autenticar o usuario
class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label = "Usuário",
        widgets = forms.TextInput(
            attrs = {
                "class" : "form-control",
                "placeholder" : "Digite seu usuário",
            }
        )
    )

    password = forms.CharField(
        label = "Senha",
        strip = False,
        widget = forms.PasswordInput(
            attrs = {
                "class" : "form-control",
                "placeholder" : "Digite sua senha"
            }
        )
    )

class CursoForm(ModelForm):
    class Meta:
        model = Curso
        fields = [
            'titulo', 'descricao',
            'carga_horaria', 'vagas',
            'data_inicio', 'nivel',
            'status',
        ]
        labels = {
            'titulo' : 'Titulo',
            'descricao' : 'Descrição',
            'carga_horaria' : 'Carga Horária',
            'vagas' : 'Vagas',
            'data_inicio' : 'Data Início',
            'nivel' : 'Nível',
            'status' : 'Status',
        }
        widgets = {
            'data_inicio': forms.DateInput(
                attrs={'type': 'date'}
            )
        }