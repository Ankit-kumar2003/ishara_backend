from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Profile, Education, Experience,
    SkillCategory, Skill, Language,
    PortfolioItem, Certification, FutureCertification,
    CoreValue, Testimonial,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display  = ('full_name', 'email', 'phone', 'is_active', 'updated_at')
    list_editable = ('is_active',)
    fieldsets = (
        ('Identity', {'fields': ('full_name', 'tagline', 'profile_image', 'resume_file', 'is_active')}),
        ('Bio',      {'fields': ('bio_short', 'bio_full')}),
        ('Personal', {'fields': ('date_of_birth', 'gender', 'nationality', 'location')}),
        ('Contact',  {'fields': ('email', 'phone', 'linkedin_url', 'availability_note')}),
    )


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display  = ('degree', 'institution', 'year', 'status', 'order', 'is_visible')
    list_editable = ('order', 'is_visible')
    list_filter   = ('status',)
    ordering      = ('order',)


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display  = ('title', 'organisation', 'duration', 'order', 'is_visible')
    list_editable = ('order', 'is_visible')
    ordering      = ('order',)


class SkillInline(admin.TabularInline):
    model  = Skill
    extra  = 1
    fields = ('name', 'level', 'icon', 'skill_type', 'order', 'is_visible')


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'color', 'order')
    list_editable= ('order',)
    inlines      = [SkillInline]


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display  = ('name', 'proficiency', 'level', 'order')
    list_editable = ('order',)


@admin.register(PortfolioItem)
class PortfolioItemAdmin(admin.ModelAdmin):
    list_display  = ('title', 'category', 'status', 'order', 'is_visible', 'created_at')
    list_editable = ('order', 'is_visible')
    list_filter   = ('category', 'is_visible')
    search_fields = ('title', 'description')
    ordering      = ('order',)


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display  = ('title', 'issuer', 'year', 'category', 'order', 'is_visible')
    list_editable = ('order', 'is_visible')
    list_filter   = ('category',)
    ordering      = ('order',)


@admin.register(FutureCertification)
class FutureCertificationAdmin(admin.ModelAdmin):
    list_display  = ('title', 'order')
    list_editable = ('order',)


@admin.register(CoreValue)
class CoreValueAdmin(admin.ModelAdmin):
    list_display  = ('title', 'icon', 'order')
    list_editable = ('order',)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display  = ('author', 'role', 'organisation', 'order', 'is_visible')
    list_editable = ('order', 'is_visible')


# Customise admin header
admin.site.site_header  = "Ishara Rashmi — Portfolio Admin"
admin.site.site_title   = "Portfolio Admin"
admin.site.index_title  = "Manage Portfolio Content"
