from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('profile/<str:username>/', views.profile, name='profile'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),

 
]
