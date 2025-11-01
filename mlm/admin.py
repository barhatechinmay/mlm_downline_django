from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Commission

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('MLM', {'fields': ('phone','referral_code','referrer','wallet_balance','rank')}),
    )
    readonly_fields = ('referral_code',)

@admin.register(Commission)
class CommissionAdmin(admin.ModelAdmin):
    list_display = ('to_user','amount','level','created_at')
