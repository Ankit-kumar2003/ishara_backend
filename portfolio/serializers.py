from rest_framework import serializers
from .models import (
    Profile, Education, Experience,
    SkillCategory, Skill, Language,
    PortfolioItem, Certification, FutureCertification,
    CoreValue, Testimonial,
)


class ProfileSerializer(serializers.ModelSerializer):
    profile_image_url = serializers.SerializerMethodField()
    resume_url        = serializers.SerializerMethodField()

    class Meta:
        model = Profile
        fields = [
            'id', 'full_name', 'tagline', 'bio_short', 'bio_full',
            'date_of_birth', 'gender', 'nationality', 'location',
            'email', 'phone', 'profile_image_url', 'resume_url',
            'linkedin_url', 'availability_note', 'updated_at',
        ]

    def get_profile_image_url(self, obj):
        if obj.profile_image:
            request = self.context.get('request')
            return request.build_absolute_uri(obj.profile_image.url) if request else obj.profile_image.url
        return None

    def get_resume_url(self, obj):
        if obj.resume_file:
            request = self.context.get('request')
            return request.build_absolute_uri(obj.resume_file.url) if request else obj.resume_file.url
        return None


class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = [
            'id', 'degree', 'institution', 'year', 'status',
            'icon', 'color', 'description', 'z_score', 'highlights', 'order',
        ]


class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = [
            'id', 'title', 'organisation', 'duration', 'exp_type',
            'icon', 'color', 'overview', 'responsibilities',
            'skills_applied', 'impact', 'start_date', 'end_date', 'order',
        ]


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ['id', 'name', 'level', 'icon', 'skill_type', 'order']


class SkillCategorySerializer(serializers.ModelSerializer):
    skills = SkillSerializer(many=True, read_only=True)

    class Meta:
        model = SkillCategory
        fields = ['id', 'name', 'icon', 'color', 'label', 'skills', 'order']


class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = ['id', 'name', 'level', 'proficiency', 'flag', 'order']


class PortfolioItemSerializer(serializers.ModelSerializer):
    file_url             = serializers.SerializerMethodField()
    category_display     = serializers.CharField(source='get_category_display', read_only=True)

    class Meta:
        model = PortfolioItem
        fields = [
            'id', 'category', 'category_display', 'icon', 'title',
            'description', 'tags', 'color', 'status', 'file_url', 'order', 'created_at',
        ]

    def get_file_url(self, obj):
        if obj.file:
            request = self.context.get('request')
            return request.build_absolute_uri(obj.file.url) if request else obj.file.url
        return None


class CertificationSerializer(serializers.ModelSerializer):
    category_display = serializers.CharField(source='get_category_display', read_only=True)

    class Meta:
        model = Certification
        fields = [
            'id', 'icon', 'title', 'issuer', 'year',
            'category', 'category_display', 'color', 'badge_text',
            'description', 'z_score', 'skills', 'order',
        ]


class FutureCertificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = FutureCertification
        fields = ['id', 'icon', 'title', 'description', 'order']


class CoreValueSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoreValue
        fields = ['id', 'icon', 'title', 'description', 'order']


class TestimonialSerializer(serializers.ModelSerializer):
    avatar_url = serializers.SerializerMethodField()

    class Meta:
        model = Testimonial
        fields = ['id', 'author', 'role', 'organisation', 'content', 'avatar_url', 'order']

    def get_avatar_url(self, obj):
        if obj.avatar:
            request = self.context.get('request')
            return request.build_absolute_uri(obj.avatar.url) if request else obj.avatar.url
        return None
