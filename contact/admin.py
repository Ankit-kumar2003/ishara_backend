from django.contrib import admin
from django.utils import timezone
from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display  = ('name', 'email', 'subject_preview', 'status', 'created_at')
    list_filter   = ('status', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'message', 'ip_address', 'user_agent', 'created_at')
    list_editable = ('status',)
    ordering      = ('-created_at',)
    date_hierarchy = 'created_at'

    fieldsets = (
        ('Sender', {
            'fields': ('name', 'email')
        }),
        ('Message', {
            'fields': ('subject', 'message')
        }),
        ('Meta', {
            'fields': ('status', 'ip_address', 'user_agent', 'created_at', 'read_at'),
            'classes': ('collapse',),
        }),
    )

    def subject_preview(self, obj):
        return obj.subject[:50] or '(no subject)'
    subject_preview.short_description = 'Subject'

    def save_model(self, request, obj, form, change):
        if change and 'status' in form.changed_data and obj.status in ('read', 'replied'):
            if not obj.read_at:
                obj.read_at = timezone.now()
        super().save_model(request, obj, form, change)
