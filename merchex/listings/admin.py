from django.contrib import admin
from listings.models import Band, Listing

class BandAdmin(admin.ModelAdmin) :
    list_display = ('name', 'date_formed', 'genre')
    search_fields = ('name',)
    list_filter = ('genre', 'active')
    fieldsets = (
        ('Info Principales', {
            'fields': ('name', 'genre', 'date_formed') 
        }),
        ('Détails Optionnels', {
            'fields': ('biography', 'official_homapage'),
            'classes': ('collapse',), # Le bloc est fermé par défaut (cliquable pour l'ouvrir)
        }),
    )

admin.site.register(Band, BandAdmin)

class ListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'band')
    
admin.site.register(Listing, ListingAdmin)
