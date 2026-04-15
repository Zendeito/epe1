from django.contrib import admin
from .models import orgso

class orgAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'direccion', 'nombre_Encargado')
    search_fields = ('nombre',)
    list_filter = ('tipo',)


admin.site.register(orgso, orgAdmin)
