from django.db import models


class Profile(models.Model):
    """Single-row table holding the owner's personal details."""
    full_name         = models.CharField(max_length=120)
    tagline           = models.CharField(max_length=200)
    bio_short         = models.TextField(help_text="Short bio shown on the Home page hero")
    bio_full          = models.TextField(help_text="Full narrative shown on About page")
    date_of_birth     = models.DateField()
    gender            = models.CharField(max_length=30)
    nationality       = models.CharField(max_length=60)
    location          = models.CharField(max_length=200)
    email             = models.EmailField()
    phone             = models.CharField(max_length=30)
    profile_image     = models.ImageField(upload_to='profile/', blank=True, null=True)
    resume_file       = models.FileField(upload_to='resume/', blank=True, null=True)
    linkedin_url      = models.URLField(blank=True)
    availability_note = models.CharField(max_length=100, default='Mon – Fri, 9am – 5pm (IST)')
    is_active         = models.BooleanField(default=True)
    updated_at        = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.full_name


class Education(models.Model):
    """Academic qualifications timeline."""
    STATUSES = [('completed', 'Completed'), ('in_progress', 'In Progress')]

    degree      = models.CharField(max_length=200)
    institution = models.CharField(max_length=200)
    year        = models.CharField(max_length=20, help_text="e.g. 2023 or Expected 2026")
    status      = models.CharField(max_length=20, choices=STATUSES, default='completed')
    icon        = models.CharField(max_length=10, default='🎓', help_text="Emoji icon")
    color       = models.CharField(max_length=10, default='#c9973a', help_text="Hex colour")
    description = models.TextField()
    z_score     = models.CharField(max_length=20, blank=True, help_text="For A/L results")
    highlights  = models.JSONField(default=list, help_text='["item1", "item2"]')
    order       = models.PositiveSmallIntegerField(default=0)
    is_visible  = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.degree} — {self.institution}"


class Experience(models.Model):
    """Work experience / internships."""
    title        = models.CharField(max_length=200)
    organisation = models.CharField(max_length=200)
    duration     = models.CharField(max_length=60, help_text="e.g. 6 Months")
    exp_type     = models.CharField(max_length=80, help_text="e.g. Teaching Internship")
    icon         = models.CharField(max_length=10, default='💼')
    color        = models.CharField(max_length=10, default='#c9973a')
    overview     = models.TextField()
    responsibilities = models.JSONField(default=list, help_text='["responsibility1", ...]')
    skills_applied   = models.JSONField(default=list, help_text='["Skill1", "Skill2"]')
    impact           = models.JSONField(default=list, help_text='["60+ students taught", ...]')
    start_date       = models.DateField(null=True, blank=True)
    end_date         = models.DateField(null=True, blank=True)
    order            = models.PositiveSmallIntegerField(default=0)
    is_visible       = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Experience"

    def __str__(self):
        return f"{self.title} @ {self.organisation}"


class SkillCategory(models.Model):
    """Groups skills — Teaching, Computer, Language, Soft."""
    name    = models.CharField(max_length=80)
    icon    = models.CharField(max_length=10, default='⚡')
    color   = models.CharField(max_length=10, default='#c9973a')
    label   = models.CharField(max_length=80, blank=True, help_text="Sub-label e.g. 'Core Competency'")
    order   = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Skill Categories"

    def __str__(self):
        return self.name


class Skill(models.Model):
    """Individual skill with proficiency level."""
    TYPES = [('bar', 'Progress Bar'), ('badge', 'Badge'), ('tool', 'Tool')]

    category    = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name        = models.CharField(max_length=100)
    level       = models.PositiveSmallIntegerField(default=80, help_text="0-100 percentage")
    icon        = models.CharField(max_length=10, blank=True)
    skill_type  = models.CharField(max_length=10, choices=TYPES, default='bar')
    order       = models.PositiveSmallIntegerField(default=0)
    is_visible  = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.name} ({self.category})"


class Language(models.Model):
    """Languages spoken."""
    name        = models.CharField(max_length=60)
    level       = models.PositiveSmallIntegerField(default=80)
    proficiency = models.CharField(max_length=80, help_text="e.g. Native Speaker")
    flag        = models.CharField(max_length=10, blank=True)
    order       = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class PortfolioItem(models.Model):
    """Portfolio showcase items (lesson plans, academic projects, etc.)."""
    CATEGORIES = [
        ('lesson_plans',       'Lesson Plans'),
        ('teaching_materials', 'Teaching Materials'),
        ('academic_projects',  'Academic Projects'),
        ('workshop_ideas',     'Workshop Ideas'),
    ]

    category    = models.CharField(max_length=40, choices=CATEGORIES)
    icon        = models.CharField(max_length=10, default='📝')
    title       = models.CharField(max_length=200)
    description = models.TextField()
    tags        = models.JSONField(default=list, help_text='["Tag1", "Tag2"]')
    color       = models.CharField(max_length=10, default='#c9973a')
    status      = models.CharField(max_length=40, default='Sample', help_text="e.g. Sample, Academic, Workshop")
    file        = models.FileField(upload_to='portfolio/', blank=True, null=True)
    order       = models.PositiveSmallIntegerField(default=0)
    is_visible  = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title


class Certification(models.Model):
    """Formal certifications and qualifications."""
    CATEGORIES = [
        ('academic',     'Academic'),
        ('technical',    'Technical'),
        ('professional', 'Professional'),
    ]

    icon        = models.CharField(max_length=10, default='📜')
    title       = models.CharField(max_length=200)
    issuer      = models.CharField(max_length=200)
    year        = models.CharField(max_length=20)
    category    = models.CharField(max_length=20, choices=CATEGORIES)
    color       = models.CharField(max_length=10, default='#c9973a')
    badge_text  = models.CharField(max_length=10, help_text="Short badge e.g. HND, NVQ4")
    description = models.TextField()
    z_score     = models.CharField(max_length=20, blank=True)
    skills      = models.JSONField(default=list)
    order       = models.PositiveSmallIntegerField(default=0)
    is_visible  = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.title} ({self.year})"


class FutureCertification(models.Model):
    """Planned / future certifications shown on the Certifications page."""
    icon        = models.CharField(max_length=10, default='🎯')
    title       = models.CharField(max_length=200)
    description = models.TextField()
    order       = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class CoreValue(models.Model):
    """Core personal values shown on the About page."""
    icon        = models.CharField(max_length=10, default='⭐')
    title       = models.CharField(max_length=80)
    description = models.TextField()
    order       = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    """Optional testimonials from supervisors/colleagues."""
    author      = models.CharField(max_length=120)
    role        = models.CharField(max_length=120)
    organisation= models.CharField(max_length=120)
    content     = models.TextField()
    avatar      = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    order       = models.PositiveSmallIntegerField(default=0)
    is_visible  = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.author} — {self.organisation}"
