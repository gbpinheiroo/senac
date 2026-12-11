from typing import Any
from django import forms
from django.forms import ModelForm
from .models import Curso
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User



# AuthenticationForm responsavel por autenticar o usuario 
class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label= "Usuário",
        widget= forms.TextInput(
            attrs={
                "class" :"form-control",
                "placeholder": "Digite seu usuário"
            }
        )
    )

    password= forms.CharField(
        label="Senha",
        strip=False,
        widget= forms.PasswordInput(
            attrs={
                "class":'form-control',
                "placeholder": "Digite sua senha"
            }
        )
    )


class CursoForm(ModelForm):
    class Meta:
        model= Curso
        fields = [
            'titulo', 'descricao',
            'carga_horaria', 'vagas',
            'data_inicio','nivel',
            'status',
            'imagem',
        ]
        labels = {
            'titulo' : 'Titulo',
            'descricao' : 'Descrição',
            'carga_horaria': 'Carga Horária',
            'vagas': 'Vagas',
            'data_inicio' : 'Data Início',
            'nivel': 'Nível',
            'status' : 'Status',
            'imagem' : 'Imagem do Curso',
        }
        widgets = {
            "imagem":forms.ClearableFileInput(
                attrs={
                    "class":"form-control",
                    "accept":"image/*"
                }
            ),
            'data_inicio': forms.DateInput(
                attrs={'type': 'date'}
            ),
            "titulo": forms.TextInput(
            attrs={"class": "form-control"}
            ),
            "descricao": forms.Textarea(
            attrs={"class": "form-control", "rows": 4}
            ),
            "carga_horaria": forms.NumberInput(
            attrs={"class": "form-control", "min": 1}
            ),
            "vagas": forms.NumberInput(
            attrs={"class": "form-control", "min": 1}
            ),
            "data_inicio": forms.DateInput(
            attrs={"class": "form-control", "type": "date"}
            ),
            "nivel": forms.TextInput(
            attrs={"class": "form-control"}
            ),
            "status": forms.Select(
            attrs={"class": "form-control"}
            )              
        }



class CadastroAlunoForm(UserCreationForm):
    first_name = forms.CharField(
        label="Nome",
        max_length= 150
    )

    last_name= forms.CharField(
        label="Sobrenome",
        max_length=150
    )

    email = forms.EmailField(
        label="Email"
    )
    
    class Meta: 
        model= User
        fields=(
            "first_name",
            "last_name",
            "username",
            "email",
            "password1",
            "password2",
        )
    
    def __init__(self, *args: Any, **kwargs: Any) :
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"

