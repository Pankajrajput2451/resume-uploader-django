from django.contrib import admin
from .models import Resume

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'email',
        'mobile',
        'state',
        'city',
        'job_city',
    )

# Register your models here.
