from rest_framework import serializers
from .models import Skill, Project, ContactMessage, PageView


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ['id', 'name', 'icon', 'percent', 'category', 'order']


class ProjectSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Project
        fields = [
            'id', 'title', 'description', 'stack',
            'status', 'status_display', 'github_url', 'demo_url',
            'is_featured', 'order', 'created_at'
        ]


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']

    def validate_message(self, value):
        if len(value) < 10:
            raise serializers.ValidationError("Сообщение слишком короткое (минимум 10 символов)")
        return value


class PageViewStatsSerializer(serializers.Serializer):
    total_views = serializers.IntegerField()
    unique_visitors = serializers.IntegerField()
    today_views = serializers.IntegerField()
    last_7_days = serializers.ListField(child=serializers.DictField())
