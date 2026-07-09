from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('appointment/', views.appointment, name='appointment'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('history/', views.history, name='history'),
    path('delete/<int:id>/', views.delete_appointment, name='delete'),
    path('edit/<int:id>/', views.edit_appointment, name='edit'),
    path('logout/', views.logout_view, name='logout'),
    path('edit-appointment/<int:id>/',views.edit_appointment),
    path('print/<int:id>/',views.print_appointment),
    path('feedback/', views.feedback),
    path('payment/', views.payment),
]
