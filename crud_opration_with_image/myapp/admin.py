from django.contrib import admin
from myapp.models import *
# Register your models here.

class empdisplay(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'age', 'dept', 'image']

    
admin.site.register(Emp)
