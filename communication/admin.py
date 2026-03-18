# communication/admin.py
from django.contrib import admin
from .models import SMSLog, SMSTemplate, SMSRecipientGroup

@admin.register(SMSLog)
class SMSLogAdmin(admin.ModelAdmin):
    list_display = ('phone_number', 'status', 'sent_at')
    list_filter = ('status', 'sent_at')
    search_fields = ('phone_number', 'message')
    ordering = ('-sent_at',)

@admin.register(SMSTemplate)
class SMSTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name', 'content')
    ordering = ('-created_at',)

@admin.register(SMSRecipientGroup)
class SMSRecipientGroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    filter_horizontal = ('users',)
    ordering = ('name',)