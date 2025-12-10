from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CharacterForm, UserRegisterForm
from .models import Character, DiceRoll

import random

#Страница регистрации
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('character_list')
    else:
        form = UserRegisterForm()
    return render(request, 'creator/register.html', {'form': form})

#Создание персонажа (только для авторизованных)
@login_required
def create_character(request):
    if request.method == 'POST':
        form = CharacterForm(request.POST)
        if form.is_valid():
            character = form.save(commit=False)
            character.owner = request.user
            character.save()
            return redirect('character_list')
    else:
        form = CharacterForm()
    return render(request, 'creator/create_character.html', {'form': form})


#Список персонажей
@login_required
def character_list(request):
    characters = Character.objects.filter(owner=request.user)
    return render(request, 'creator/character_list.html', {'characters': characters})

#Бросок кубика
@login_required
def roll_dice_ajax(request):
    character_id = request.GET.get('character_id')
    sides = int(request.GET.get('sides', 6))
    character = get_object_or_404(Character, id=character_id, owner=request.user)

    result = random.randint(1, sides)

    text = f"d{sides}: {result}"

    DiceRoll.objects.create(character=character, value=result, sides=sides, text=text)

    rolls = DiceRoll.objects.filter(character=character).order_by('-id')
    if rolls.count() > 5:
        for old in rolls[5:]:
            old.delete()

    return JsonResponse({'result': result, 'sides': sides})


#Редактирование персонажа
@login_required
def edit_character(request, character_id):
    character = get_object_or_404(Character, id=character_id, owner=request.user)

    if request.method == 'POST':
        form = CharacterForm(request.POST, instance=character)
        if form.is_valid():
            form.save()
            return redirect('character_list')
    else:
        form = CharacterForm(instance=character)

    last_rolls = DiceRoll.objects.filter(character=character).order_by('-timestamp')[:5]

    return render(request, 'creator/edit_character.html', {
        'form': form,
        'character': character,
        'last_rolls': last_rolls,
    })

#Удаление персонажа
@login_required
def delete_character(request, character_id):
    character = get_object_or_404(Character, id=character_id, owner=request.user)
    if request.method == 'POST':
        character.delete()
        return redirect('character_list')
    return redirect('character_list')

@login_required
def get_roll_history(request):
    character_id = request.GET.get("character_id")
    character = get_object_or_404(Character, id=character_id, owner=request.user)

    rolls = DiceRoll.objects.filter(character=character).order_by('-id')[:5]

    data = [{"text": r.text or f"d{r.sides}: {r.value}"} for r in rolls]

    return JsonResponse({"last_rolls": data})

# Проверка характеристики
@login_required
def roll_stat(request):
    if request.method == "POST":
        value = int(request.POST.get("value", 0))
        stat = request.POST.get("stat")
        character_id = request.POST.get("character_id")

        d20 = random.randint(1, 20)
        modifier = (value - 10) // 2
        result = d20 + modifier

        names = {
            "strength": "Сила",
            "dexterity": "Ловкость",
            "constitution": "Телосложение",
            "intelligence": "Интеллект",
            "wisdom": "Мудрость",
            "charisma": "Харизма"
        }

        stat_name = names[stat]

        if d20 == 20:
            text = f"{stat_name}: Критическая удача!"
        elif d20 == 1:
            text = f"{stat_name}: Критическая неудача!"
        else:
            text = f"{stat_name}: {result}"

        DiceRoll.objects.create(
            character_id=character_id,
            sides=20,
            value=result,
            text=text
        )

        rolls = DiceRoll.objects.filter(character_id=character_id).order_by('-id')
        if rolls.count() > 5:
            for r in rolls[5:]:
                r.delete()

        return JsonResponse({"ok": True})