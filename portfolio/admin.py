from django.contrib import admin
from .models import Project, Skill, Experience


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'order')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('category',)
    search_fields = ('title', 'summary')


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'level', 'order')
    list_editable = ('order',)
    list_filter = ('category', 'level')


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization', 'start_date', 'end_date', 'order')
    list_editable = ('order',)
