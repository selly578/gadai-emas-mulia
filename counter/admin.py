from django.contrib import admin
from .models import Params

# Register your models here.

@admin.register(Params)
class ParamsAdmin(admin.ModelAdmin):
    list_display = ['gold_price','rent_price']

