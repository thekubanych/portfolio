from django.urls import path
from . import views

urlpatterns = [
    # Навыки
    path('skills/', views.skills_list, name='skills-list'),

    # Проекты
    path('projects/', views.projects_list, name='projects-list'),
    path('projects/<int:pk>/', views.project_detail, name='project-detail'),

    # Форма контакта
    path('contact/', views.contact_send, name='contact-send'),

    # Статистика просмотров
    path('stats/', views.page_views_stats, name='page-stats'),
]
