from django.db import models


class Skill(models.Model):
    """Навык с прогресс-баром"""
    CATEGORY_CHOICES = [
        ('backend', 'Backend'),
        ('database', 'Database'),
        ('tools', 'Tools'),
        ('other', 'Other'),
    ]
    name = models.CharField(max_length=100, verbose_name='Название')
    icon = models.CharField(max_length=10, default='💻', verbose_name='Иконка (emoji)')
    percent = models.PositiveIntegerField(default=50, verbose_name='Уровень (%)')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='backend', verbose_name='Категория')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок')
    is_active = models.BooleanField(default=True, verbose_name='Показывать')

    class Meta:
        ordering = ['order']
        verbose_name = 'Навык'
        verbose_name_plural = 'Навыки'

    def __str__(self):
        return f"{self.icon} {self.name} ({self.percent}%)"


class Project(models.Model):
    """Проект в портфолио"""
    STATUS_CHOICES = [
        ('active', 'В процессе'),
        ('done', 'Завершён'),
        ('planned', 'Планируется'),
    ]
    title = models.CharField(max_length=200, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    stack = models.JSONField(default=list, verbose_name='Стек технологий')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name='Статус')
    github_url = models.URLField(blank=True, verbose_name='GitHub ссылка')
    demo_url = models.URLField(blank=True, verbose_name='Demo ссылка')
    is_featured = models.BooleanField(default=False, verbose_name='Главный проект')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок')
    is_active = models.BooleanField(default=True, verbose_name='Показывать')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    """Сообщения из формы контакта"""
    STATUS_CHOICES = [
        ('new', 'Новое'),
        ('read', 'Прочитано'),
        ('replied', 'Отвечено'),
    ]
    name = models.CharField(max_length=100, verbose_name='Имя')
    email = models.EmailField(verbose_name='Email')
    subject = models.CharField(max_length=200, verbose_name='Тема')
    message = models.TextField(verbose_name='Сообщение')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name='Статус')
    ip_address = models.GenericIPAddressField(null=True, blank=True, verbose_name='IP адрес')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'

    def __str__(self):
        return f"{self.name} — {self.subject} ({self.get_status_display()})"


class PageView(models.Model):
    """Счётчик просмотров портфолио"""
    date = models.DateField(auto_now_add=True, verbose_name='Дата')
    count = models.PositiveIntegerField(default=0, verbose_name='Просмотры')
    unique_ips = models.JSONField(default=list, verbose_name='Уникальные IP')

    class Meta:
        ordering = ['-date']
        verbose_name = 'Просмотры'
        verbose_name_plural = 'Просмотры по дням'

    def __str__(self):
        return f"{self.date} — {self.count} просмотров"

    @classmethod
    def get_total(cls):
        return sum(cls.objects.values_list('count', flat=True))

    @classmethod
    def get_unique_total(cls):
        all_ips = set()
        for row in cls.objects.values_list('unique_ips', flat=True):
            all_ips.update(row)
        return len(all_ips)
