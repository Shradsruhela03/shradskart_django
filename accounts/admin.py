from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Account

class AccountAdmin(UserAdmin):
    list_display = ('email','first_name','last_name','username','is_active')
    # readonly_fields = ('date_joined','last_login')
    list_display_links = ('email','first_name','last_name')
    readonly_fields = ('date_joined','last_login')
    ordering = ('-date_joined',)
    # search_fields = ('email','first_name','last_name')
    filter_horizontal = ()
    list_filter = ()
    fieldsets = ()

admin.site.register(Account,AccountAdmin)

# Register your models here.
