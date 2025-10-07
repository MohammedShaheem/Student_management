from django.contrib import admin
from .models import Students
# Register your models here.

class AdminStudent(admin.ModelAdmin):
    list_display = ('first_name','last_name','age','roll_no')

admin.site.register(Students,AdminStudent)
