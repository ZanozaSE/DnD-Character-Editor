from django.db import models
from django.contrib.auth.models import User


class Character(models.Model):
    RACE_CHOICES = [
        ('человек', 'Человек'),
        ('эльф', 'Эльф'),
        ('дворф', 'Дворф'),
        ('гном', 'Гном'),
        ('орк', 'Орк'),
        ('полурослик', 'Полурослик'),
        ('драконорожденный', 'Драконорожденный'),
        ('полуорк', 'Полуорк'),
        ('полуэльф', 'Полуэльф'),
        ('тифлинг', 'Тифлинг'),
    ]

    CLASS_CHOICES = [
        ('воин', 'Воин'),
        ('волшебник', 'Волшебник'),
        ('плут', 'Плут'),
        ('жрец', 'Жрец'),
        ('варвар', 'Варвар'),
        ('бард', 'Бард'),
        ('друид', 'Друид'),
        ('колдун', 'Колдун'),
        ('монах', 'Монах'),
        ('паладин', 'Паладин'),
        ('следопыт', 'Следопыт'),
        ('чародей', 'Чародей'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    race = models.CharField(max_length=20, choices=RACE_CHOICES)
    char_class = models.CharField(max_length=20, choices=CLASS_CHOICES)
    strength = models.IntegerField()
    dexterity = models.IntegerField()
    constitution = models.IntegerField()
    intelligence = models.IntegerField()
    wisdom = models.IntegerField()
    charisma = models.IntegerField()

    def __str__(self):
        return self.name


class DiceRoll(models.Model):
    character = models.ForeignKey('Character', on_delete=models.CASCADE)
    sides = models.IntegerField()
    value = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    text = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.text or f"d{self.sides}: {self.value}"