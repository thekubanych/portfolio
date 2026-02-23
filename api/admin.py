from django.contrib import admin
from django.utils.html import format_html, format_html_join
from django.utils.safestring import mark_safe
from .models import Skill, Project, ContactMessage, PageView


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['icon', 'name', 'percent_bar', 'category', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['category', 'is_active']
    ordering = ['order']

    def percent_bar(self, obj):
        color = '#6c47ff' if obj.percent >= 70 else '#00ffb3' if obj.percent >= 50 else '#ff3d6b'
        return format_html(
            '<div style="width:120px;background:#eee;border-radius:4px">'
            '<div style="width:{}%;background:{};height:8px;border-radius:4px"></div>'
            '</div> {}%',
            obj.percent, color, obj.percent
        )
    percent_bar.short_description = 'Уровень'


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'status_badge', 'stack_display', 'is_featured', 'order', 'is_active']
    list_editable = ['is_featured', 'order', 'is_active']
    list_filter = ['status', 'is_featured', 'is_active']
    search_fields = ['title', 'description']
    ordering = ['order']

    def status_badge(self, obj):
        colors = {'active': '#00ffb3', 'done': '#6c47ff', 'planned': '#ff3d6b'}
        color = colors.get(obj.status, '#888')
        return format_html(
            '<span style="background:{};color:#000;padding:2px 10px;border-radius:20px;font-size:11px">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = 'Статус'

    def stack_display(self, obj):
        if not obj.stack:
            return '-'

        # если stack = список строк
        chips = "".join(
            f'<span style="background:#1a1a2e;color:#6c47ff;padding:2px 8px;border-radius:4px;font-size:11px;margin:2px">{s}</span>'
            for s in obj.stack[:4]
        )

        return mark_safe(chips)

    stack_display.short_description = 'Стек'


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'status_badge', 'created_at']
    list_filter = ['status']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['name', 'email', 'subject', 'message', 'ip_address', 'created_at']
    ordering = ['-created_at']

    def status_badge(self, obj):
        colors = {'new': '#ff3d6b', 'read': '#ffaa00', 'replied': '#00ffb3'}
        color = colors.get(obj.status, '#888')
        return format_html(
            '<span style="background:{};color:#000;padding:2px 10px;border-radius:20px;font-size:11px">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = 'Статус'

    def has_add_permission(self, request):
        return False


@admin.register(PageView)
class PageViewAdmin(admin.ModelAdmin):
    list_display = ['date', 'count', 'unique_count']
    readonly_fields = ['date', 'count', 'unique_ips']
    ordering = ['-date']

    def unique_count(self, obj):
        return len(obj.unique_ips)

    unique_count.short_description = 'Уникальных'

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False