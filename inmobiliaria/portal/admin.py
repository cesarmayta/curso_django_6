from django.contrib import admin
from .models import *

class ImagenInline(admin.TabularInline):
    model = ImagenInmueble

class InmuebleAdmin(admin.ModelAdmin):
    list_display = ('titulo','precio','ciudad','tipo','agente')
    search_fields = ('titulo','ciudad')
    list_filter = ('tipo','ciudad')
    inlines = [ImagenInline]

admin.site.register(TipoInmueble)
admin.site.register(Agente)
admin.site.register(Inmueble, InmuebleAdmin)
admin.site.register(Comentario)
admin.site.register(Favorito)