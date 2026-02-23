import requests
from datetime import date, timedelta
from django.conf import settings
from django.core.mail import send_mail
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Skill, Project, ContactMessage, PageView
from .serializers import (
    SkillSerializer, ProjectSerializer,
    ContactMessageSerializer, PageViewStatsSerializer
)


# ─────────────────────────────────────────
# SKILLS
# ─────────────────────────────────────────

@api_view(['GET'])
def skills_list(request):
    """Список всех навыков"""
    skills = Skill.objects.filter(is_active=True)
    serializer = SkillSerializer(skills, many=True)
    return Response(serializer.data)


# ─────────────────────────────────────────
# PROJECTS
# ─────────────────────────────────────────

@api_view(['GET'])
def projects_list(request):
    """Список всех проектов"""
    projects = Project.objects.filter(is_active=True)
    serializer = ProjectSerializer(projects, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def project_detail(request, pk):
    """Детали одного проекта"""
    try:
        project = Project.objects.get(pk=pk, is_active=True)
    except Project.DoesNotExist:
        return Response({'error': 'Проект не найден'}, status=status.HTTP_404_NOT_FOUND)
    serializer = ProjectSerializer(project)
    return Response(serializer.data)


# ─────────────────────────────────────────
# CONTACT FORM
# ─────────────────────────────────────────

@api_view(['POST'])
def contact_send(request):
    """Отправка сообщения из формы контакта"""
    serializer = ContactMessageSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # Сохраняем в базу
    ip = get_client_ip(request)
    msg = ContactMessage.objects.create(
        ip_address=ip,
        **serializer.validated_data
    )

    # Отправляем уведомление в Telegram
    send_telegram_notification(msg)

    # Отправляем email (опционально)
    try:
        send_mail(
            subject=f'[Portfolio] {msg.subject}',
            message=f'От: {msg.name} <{msg.email}>\n\n{msg.message}',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[settings.CONTACT_EMAIL],
            fail_silently=True,
        )
    except Exception:
        pass  # если email не настроен — просто игнорируем

    return Response(
        {'success': True, 'message': 'Сообщение отправлено! Отвечу как можно скорее.'},
        status=status.HTTP_201_CREATED
    )


# ─────────────────────────────────────────
# PAGE VIEWS — статистика просмотров
# ─────────────────────────────────────────

@api_view(['GET'])
def page_views_stats(request):
    """Статистика просмотров портфолио"""
    today = date.today()
    last_7 = []
    for i in range(6, -1, -1):
        d = today - timedelta(days=i)
        try:
            pv = PageView.objects.get(date=d)
            count = pv.count
        except PageView.DoesNotExist:
            count = 0
        last_7.append({'date': str(d), 'views': count})

    try:
        today_obj = PageView.objects.get(date=today)
        today_views = today_obj.count
    except PageView.DoesNotExist:
        today_views = 0

    data = {
        'total_views': PageView.get_total(),
        'unique_visitors': PageView.get_unique_total(),
        'today_views': today_views,
        'last_7_days': last_7,
    }
    return Response(data)


# ─────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────

def get_client_ip(request):
    x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded:
        return x_forwarded.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')


def send_telegram_notification(msg: ContactMessage):
    """Отправляет уведомление о новом сообщении в Telegram"""
    token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID
    if not token or not chat_id:
        return

    text = (
        f"📬 *Новое сообщение с портфолио!*\n\n"
        f"👤 *Имя:* {msg.name}\n"
        f"📧 *Email:* {msg.email}\n"
        f"📝 *Тема:* {msg.subject}\n\n"
        f"💬 *Сообщение:*\n{msg.message}"
    )
    try:
        requests.post(
            f'https://api.telegram.org/bot{token}/sendMessage',
            json={'chat_id': chat_id, 'text': text, 'parse_mode': 'Markdown'},
            timeout=5
        )
    except Exception:
        pass
