from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('applications/', views.my_applications, name='my_applications'),
    path('applications/new/', views.create_application, name='create_application'),
    path('applications/<int:pk>/review/', views.create_review, name='create_review'),
    path('manager/', views.manager_view, name='manager'),
    path('manager/<int:pk>/status/', views.change_status, name='change_status'),
]
