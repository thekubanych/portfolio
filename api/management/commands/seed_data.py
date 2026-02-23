from django.core.management.base import BaseCommand
from api.models import Skill, Project


class Command(BaseCommand):
    help = 'Заполняет базу начальными данными'

    def handle(self, *args, **kwargs):
        # Навыки
        skills_data = [
            {'name': 'Python', 'icon': '🐍', 'percent': 75, 'category': 'backend', 'order': 1},
            {'name': 'FastAPI', 'icon': '⚡', 'percent': 65, 'category': 'backend', 'order': 2},
            {'name': 'Django', 'icon': '🎸', 'percent': 60, 'category': 'backend', 'order': 3},
            {'name': 'PostgreSQL', 'icon': '🗄️', 'percent': 60, 'category': 'database', 'order': 4},
            {'name': 'Git / GitHub', 'icon': '🐙', 'percent': 70, 'category': 'tools', 'order': 5},
            {'name': 'Linux / Terminal', 'icon': '🐧', 'percent': 55, 'category': 'tools', 'order': 6},
        ]
        for s in skills_data:
            Skill.objects.get_or_create(name=s['name'], defaults=s)
        self.stdout.write(self.style.SUCCESS(f'✅ Создано навыков: {len(skills_data)}'))

        # Проекты
        projects_data = [
            {
                'title': 'Backend API приложение',
                'description': 'Серверная часть веб-приложения с авторизацией, работой с БД и документацией через Swagger.',
                'stack': ['Python', 'FastAPI', 'PostgreSQL', 'JWT'],
                'status': 'active',
                'is_featured': True,
                'order': 1,
            },
            {
                'title': 'Telegram Bot',
                'description': 'Бот на Python с aiogram. Автоматизация задач, inline-кнопки, работа с внешними API.',
                'stack': ['Python', 'aiogram', 'Telegram API'],
                'status': 'done',
                'order': 2,
            },
            {
                'title': 'Студ. проекты БГУ',
                'description': 'Учебные работы по программированию и информационным технологиям.',
                'stack': ['Python', 'Учёба', 'БГУ'],
                'status': 'active',
                'order': 3,
            },
        ]
        for p in projects_data:
            Project.objects.get_or_create(title=p['title'], defaults=p)
        self.stdout.write(self.style.SUCCESS(f'✅ Создано проектов: {len(projects_data)}'))
        self.stdout.write(self.style.SUCCESS('🚀 База данных заполнена!'))
