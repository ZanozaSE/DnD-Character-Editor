from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Character

class CharacterForm(forms.ModelForm):

    class Meta:
        model = Character
        exclude = ['owner']
        fields = '__all__'
        labels = {
            'name': 'Имя',
            'race': 'Раса',
            'char_class': 'Класс',
            'strength': 'Сила',
            'dexterity': 'Ловкость',
            'constitution': 'Телосложение',
            'intelligence': 'Интеллект',
            'wisdom': 'Мудрость',
            'charisma': 'Харизма',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Введите имя персонажа'}),
            'strength': forms.NumberInput(attrs={'placeholder': '0–20'}),
            'dexterity': forms.NumberInput(attrs={'placeholder': '0–20'}),
            'constitution': forms.NumberInput(attrs={'placeholder': '0–20'}),
            'intelligence': forms.NumberInput(attrs={'placeholder': '0–20'}),
            'wisdom': forms.NumberInput(attrs={'placeholder': '0–20'}),
            'charisma': forms.NumberInput(attrs={'placeholder': '0–20'}),
        }

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']
