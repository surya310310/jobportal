from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('create/', views.job_create, name='job_create'),
    path('<int:pk>/', views.job_detail, name='job_detail'),
    path('<int:pk>/edit/', views.job_edit, name='job_edit'),
    path('<int:pk>/delete/', views.job_delete, name='job_delete'),
    path('<int:pk>/apply/', views.apply_job, name='apply_job'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('<int:pk>/applicants/', views.job_applicants, name='job_applicants'),
    path('application/<int:pk>/status/', views.update_status, name='update_status'),
    path('dashboard/', views.recruiter_dashboard, name='recruiter_dashboard'),
]