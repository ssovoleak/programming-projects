from django.contrib import admin
from .models import Pet, CustomUser
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('name', 'species', 'age', 'status', 'adoption_fee', 'date_added')
    list_filter = ('species', 'status', 'state')
    search_fields = ('name', 'breed', 'suburb')
    readonly_fields = ('date_added',)

@admin.register(CustomUser)
class CustomUserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'role', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_superuser')
