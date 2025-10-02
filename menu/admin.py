# django imports
from django.contrib import admin

# local imports
from . import models

admin.site.register(models.Category)

@admin.register(models.Item)
class ItemAdmin(admin.ModelAdmin):
    readonly_fields = ("get_final_price",)
