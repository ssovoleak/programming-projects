from django.contrib import admin
from .models import AdoptionApplication

@admin.register(AdoptionApplication)
class AdoptionApplicationAdmin(admin.ModelAdmin):
    # List view 
    list_display = ('animal', 'adopter', 'decision', 'application_date')

    readonly_fields = ('application_date',)

    # Group fields
    fieldsets = (
        ('Application Info', {
            'fields': (
                'animal',
                'adopter',
                'reviewer',
                'application_reason',
                'decision',
                'application_date',
            )
        }),
        ('Home Details', {
            'fields': (
                'suburb',
                'state',
                'yard_size',
                'dwelling_type',
                'home_ownership',
                'children',
                'other_pets',
            )
        }),
    )