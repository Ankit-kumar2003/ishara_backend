from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import (
    Profile, Education, Experience,
    SkillCategory, Language,
    PortfolioItem, Certification, FutureCertification,
    CoreValue, Testimonial,
)
from .serializers import (
    ProfileSerializer, EducationSerializer, ExperienceSerializer,
    SkillCategorySerializer, LanguageSerializer,
    PortfolioItemSerializer, CertificationSerializer,
    FutureCertificationSerializer, CoreValueSerializer,
    TestimonialSerializer,
)


# ── Profile ──────────────────────────────────────────────────────────────────

@api_view(['GET'])
def profile(request):
    """
    GET /api/portfolio/profile/
    Returns the single active profile record.
    Used by: Home hero, About page header, Footer.
    """
    try:
        p = Profile.objects.get(is_active=True)
        serializer = ProfileSerializer(p, context={'request': request})
        return Response(serializer.data)
    except Profile.DoesNotExist:
        return Response({'detail': 'Profile not found.'}, status=status.HTTP_404_NOT_FOUND)


# ── Education ─────────────────────────────────────────────────────────────────

@api_view(['GET'])
def education_list(request):
    """
    GET /api/portfolio/education/
    Returns all visible education records ordered by `order`.
    Used by: Education page.
    """
    qs = Education.objects.filter(is_visible=True)
    serializer = EducationSerializer(qs, many=True)
    return Response(serializer.data)


# ── Experience ────────────────────────────────────────────────────────────────

@api_view(['GET'])
def experience_list(request):
    """
    GET /api/portfolio/experience/
    Returns all visible experience records.
    Used by: Experience page.
    """
    qs = Experience.objects.filter(is_visible=True)
    serializer = ExperienceSerializer(qs, many=True)
    return Response(serializer.data)


# ── Skills ────────────────────────────────────────────────────────────────────

@api_view(['GET'])
def skills_list(request):
    """
    GET /api/portfolio/skills/
    Returns skill categories with their nested skills.
    Also returns languages.
    Used by: Skills page.
    """
    categories = SkillCategory.objects.prefetch_related('skills').all()
    languages  = Language.objects.all()

    return Response({
        'categories': SkillCategorySerializer(categories, many=True).data,
        'languages':  LanguageSerializer(languages, many=True).data,
    })


# ── Portfolio ─────────────────────────────────────────────────────────────────

@api_view(['GET'])
def portfolio_list(request):
    """
    GET /api/portfolio/items/
    Optional query param: ?category=lesson_plans
    Returns all visible portfolio items, optionally filtered by category.
    Used by: Portfolio page.
    """
    qs = PortfolioItem.objects.filter(is_visible=True)
    category = request.query_params.get('category', None)
    if category:
        qs = qs.filter(category=category)

    serializer = PortfolioItemSerializer(qs, many=True, context={'request': request})
    return Response(serializer.data)


@api_view(['GET'])
def portfolio_categories(request):
    """
    GET /api/portfolio/items/categories/
    Returns all unique category values with display names.
    Used by: Portfolio filter tabs.
    """
    cats = PortfolioItem.objects.filter(is_visible=True).values_list('category', flat=True).distinct()
    choices = dict(PortfolioItem.CATEGORIES)
    result = [{'value': c, 'label': choices.get(c, c)} for c in cats]
    return Response(result)


# ── Certifications ────────────────────────────────────────────────────────────

@api_view(['GET'])
def certification_list(request):
    """
    GET /api/portfolio/certifications/
    Optional query param: ?category=academic
    Returns certifications + future certifications.
    Used by: Certifications page.
    """
    qs = Certification.objects.filter(is_visible=True)
    category = request.query_params.get('category', None)
    if category:
        qs = qs.filter(category=category)

    future = FutureCertification.objects.all()

    return Response({
        'certifications':        CertificationSerializer(qs, many=True).data,
        'future_certifications': FutureCertificationSerializer(future, many=True).data,
    })


# ── About ─────────────────────────────────────────────────────────────────────

@api_view(['GET'])
def about_data(request):
    """
    GET /api/portfolio/about/
    Returns profile + core values + testimonials in one call.
    Used by: About page.
    """
    try:
        p = Profile.objects.get(is_active=True)
        profile_data = ProfileSerializer(p, context={'request': request}).data
    except Profile.DoesNotExist:
        profile_data = None

    values       = CoreValue.objects.all()
    testimonials = Testimonial.objects.filter(is_visible=True)

    return Response({
        'profile':      profile_data,
        'core_values':  CoreValueSerializer(values, many=True).data,
        'testimonials': TestimonialSerializer(testimonials, many=True, context={'request': request}).data,
    })


# ── Home summary ──────────────────────────────────────────────────────────────

@api_view(['GET'])
def home_summary(request):
    """
    GET /api/portfolio/home/
    Returns a lightweight summary for the Home page.
    Includes profile, stats counts, and highlights.
    """
    try:
        p = Profile.objects.get(is_active=True)
        profile_data = ProfileSerializer(p, context={'request': request}).data
    except Profile.DoesNotExist:
        profile_data = None

    stats = {
        'months_experience': '12+',
        'students_taught':   '60+',
        'qualifications':    Education.objects.filter(is_visible=True).count(),
        'institutions':      Experience.objects.filter(is_visible=True).count(),
    }

    return Response({
        'profile': profile_data,
        'stats':   stats,
    })
