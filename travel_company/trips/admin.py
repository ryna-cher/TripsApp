from django.contrib import admin
from .models import TravelProject, ProjectPlace

class ProjectPlaceInline(admin.TabularInline):
    model = ProjectPlace
    extra = 0

@admin.register(TravelProject)
class TravelProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'completed')
    inlines = [ProjectPlaceInline]

admin.site.register(ProjectPlace)

