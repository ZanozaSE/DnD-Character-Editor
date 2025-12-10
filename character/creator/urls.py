from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path('create/', views.create_character, name='create_character'),
    path('list/', views.character_list, name='character_list'),
    path('edit/<int:character_id>/', views.edit_character, name='edit_character'),
    path('roll-dice-ajax/', views.roll_dice_ajax, name='roll_dice_ajax'),
    path('delete/<int:character_id>/', views.delete_character, name='delete_character'),
    path('logout/', LogoutView.as_view(template_name='logout.html'), name='logout'),
    path('get-roll-history/', views.get_roll_history, name='get_roll_history'),
    path("roll_stat/", views.roll_stat, name="roll_stat"),
]