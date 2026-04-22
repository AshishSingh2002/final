from . import views
from django.urls import path
from django.contrib.auth import views as auth_views 

app_name = 'tweetapp'

urlpatterns = [
# ========== TWEET ROUTES ==========
    path('', views.tweet_list, name='tweet_list'),
    path('create/', views.tweet_create, name='tweet_create'),
    path('<int:tweet_id>/edit/', views.tweet_edit, name='tweet_edit'),
    path('<int:tweet_id>/delete/', views.tweet_delete, name='tweet_delete'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
] 