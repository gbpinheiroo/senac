from django import forms
from .models import Curso

class CursoForm(forms.ModelForm):
    class Meta:
        model : Curso
        fields = [
            'titulo', 'descricao',
            'carga_horaria', 'vagas',
            'data_inicio', 'nivel',
            'status'
        ]
        widgets = {
            'data_inicio': forms.DateInput(
                attrs={'type': 'date'}
            )
        }