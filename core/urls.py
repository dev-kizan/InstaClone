from django.urls import path
from core import views

urlpatterns = [
    path('', views.home, name='home'),
    path('newpost/', views.newpost, name='newpost'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('like/<int:post_id>/', views.like_post, name='like_post')
]
