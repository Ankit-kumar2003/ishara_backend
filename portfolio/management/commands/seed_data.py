"""
Management command to seed the database with Ishara Rashmi's portfolio data.

Usage:
    python manage.py seed_data          # Seed (skip if data exists)
    python manage.py seed_data --reset  # Delete everything then re-seed
"""

from django.core.management.base import BaseCommand
from django.utils.dateparse import parse_date
from portfolio.models import (
    Profile,
    Education,
    Experience,
    SkillCategory,
    Skill,
    Language,
    PortfolioItem,
    Certification,
    FutureCertification,
    CoreValue,
    Testimonial,
)


class Command(BaseCommand):
    help = "Seed the database with Ishara Rashmi's portfolio data"

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Delete all existing data before seeding",
        )

    def handle(self, *args, **options):
        if options["reset"]:
            self.stdout.write("🗑  Deleting existing data...")
            Profile.objects.all().delete()
            Education.objects.all().delete()
            Experience.objects.all().delete()
            SkillCategory.objects.all().delete()
            Language.objects.all().delete()
            PortfolioItem.objects.all().delete()
            Certification.objects.all().delete()
            FutureCertification.objects.all().delete()
            CoreValue.objects.all().delete()
            Testimonial.objects.all().delete()

        self._seed_profile()
        self._seed_education()
        self._seed_experience()
        self._seed_skills()
        self._seed_portfolio()
        self._seed_certifications()
        self._seed_core_values()

        self.stdout.write(self.style.SUCCESS("✅  Database seeded successfully!"))

    # ── Profile ────────────────────────────────────────────────────────────
    def _seed_profile(self):
        if Profile.objects.exists():
            self.stdout.write("  Profile already exists — skipping.")
            return
        Profile.objects.create(
            full_name="Ishara Rashmi",
            tagline="English Educator · Communicator · Lifelong Learner",
            bio_short=(
                "A passionate English language educator with an HND in English and 12+ months "
                "of hands-on classroom and university experience. Committed to inspiring students "
                "through creative, student-centered teaching."
            ),
            bio_full=(
                "I grew up in Medawachchiya, Sri Lanka, where the desire to communicate beyond boundaries "
                "drew me towards the English language. From my earliest school days, I found that a good "
                "teacher could change everything — and I knew I wanted to be that person for others.\n\n"
                "After completing my A/Levels with a focus on the Arts, I pursued the Higher National Diploma "
                "in English at SLIATE, deepening both my language expertise and my pedagogical understanding. "
                "Alongside this, I earned a NVQ Level 4 in Computer Studies — recognising that today's "
                "educators need digital fluency too.\n\n"
                "My two 6-month internships gave me hands-on experience across the full spectrum of educational "
                "environments. Today, I'm following a BA in Social Sciences at The Open University of Sri Lanka, "
                "continuing to grow as a thinker, a communicator, and an educator."
            ),
            date_of_birth=parse_date("2000-07-16"),
            gender="Female",
            nationality="Sri Lankan",
            location="No. 35, Isinbassagama, Medawachchiya, Sri Lanka",
            email="ishararashmi2000@gmail.com",
            phone="077 323 4899",
            availability_note="Mon – Fri, 9am – 5pm (IST)",
            is_active=True,
        )
        self.stdout.write("  ✓ Profile created.")

    # ── Education ──────────────────────────────────────────────────────────
    def _seed_education(self):
        if Education.objects.exists():
            self.stdout.write("  Education already exists — skipping.")
            return
        items = [
            dict(
                degree="Bachelor of Arts (BA) in Social Sciences",
                institution="The Open University of Sri Lanka",
                year="Expected 2026",
                status="in_progress",
                icon="🎓",
                color="#2a9d8f",
                description=(
                    "Currently following a BA programme encompassing sociology, political science, history, "
                    "and communication. This degree deepens understanding of society and human interaction — "
                    "directly enriching the teaching approach."
                ),
                highlights=[
                    "Social Sciences",
                    "Research Methods",
                    "Academic Writing",
                    "Critical Analysis",
                ],
                order=1,
            ),
            dict(
                degree="Higher National Diploma (HND) in English",
                institution="SLIATE – Sri Lanka Institute of Advanced Technological Education",
                year="2023",
                status="completed",
                icon="📖",
                color="#c9973a",
                description=(
                    "The cornerstone of academic formation. This comprehensive diploma covers linguistics, "
                    "literature, communication theory, and pedagogy — equipping with the knowledge and tools "
                    "to teach English at a high level."
                ),
                highlights=[
                    "Linguistics & Language Studies",
                    "English Literature",
                    "Communication & Rhetoric",
                    "Teaching Methodology",
                ],
                order=2,
            ),
            dict(
                degree="NVQ Level 4 in Computer Studies",
                institution="Vocational Training Authority of Sri Lanka",
                year="2022",
                status="completed",
                icon="💻",
                color="#c9973a",
                description=(
                    "A nationally recognised qualification in information technology, covering computer applications, "
                    "data management, and digital communication. Ensures modern digital skills in the classroom."
                ),
                highlights=[
                    "MS Office Suite",
                    "Data Entry & Management",
                    "Digital Communication",
                    "IT Fundamentals",
                ],
                order=3,
            ),
            dict(
                degree="G.C.E. Advanced Level — Arts Stream",
                institution="Isinbassagama",
                year="2020",
                status="completed",
                icon="📚",
                color="#c9973a",
                description=(
                    "Completed the Sri Lankan Advanced Level examinations in the Arts stream with a commendable "
                    "Z-Score of 1.0350, demonstrating consistent academic performance."
                ),
                z_score="1.0350",
                highlights=[
                    "Geography (B)",
                    "Political Science (B)",
                    "Sinhala (B)",
                    "General English (S)",
                ],
                order=4,
            ),
            dict(
                degree="G.C.E. Ordinary Level",
                institution="Isinbassagama",
                year="2017",
                status="completed",
                icon="🏫",
                color="#c9973a",
                description="Passed 9 subjects at the Ordinary Level, demonstrating a broad academic foundation across sciences, humanities, and languages.",
                highlights=[
                    "Buddhism (A)",
                    "English (B)",
                    "Sinhala (B)",
                    "Science (C)",
                    "History (C)",
                    "Civic Education (C)",
                ],
                order=5,
            ),
        ]
        for item in items:
            Education.objects.create(**item)
        self.stdout.write(f"  ✓ {len(items)} education records created.")

    # ── Experience ─────────────────────────────────────────────────────────
    def _seed_experience(self):
        if Experience.objects.exists():
            self.stdout.write("  Experience already exists — skipping.")
            return
        items = [
            dict(
                title="English Teaching Intern",
                organisation="A/Isipathana Mahavidyalaya",
                duration="6 Months",
                exp_type="Teaching Internship",
                icon="🏫",
                color="#c9973a",
                overview=(
                    "A formative 6-month teaching internship where English lessons were delivered to over 60 "
                    "students across multiple grade levels in a structured school environment."
                ),
                responsibilities=[
                    "Delivered structured English language lessons to 60+ students across multiple grade levels, focusing on reading, writing, speaking and listening skills.",
                    "Designed weekly lesson plans and learning materials aligned with the national curriculum, ensuring consistency and measurable learning outcomes.",
                    "Assessed student progress through assignments, quizzes, and verbal activities; provided targeted feedback that contributed to improved classroom participation.",
                    "Adapted teaching strategies to accommodate different learning styles and abilities, fostering an inclusive classroom environment.",
                    "Collaborated with senior teachers and faculty to refine lesson delivery and integrate best practices in English language instruction.",
                    "Organised classroom activities and group exercises that encouraged collaborative learning and peer communication.",
                ],
                skills_applied=[
                    "Lesson Planning",
                    "Curriculum Design",
                    "Student Assessment",
                    "Classroom Management",
                    "Differentiated Instruction",
                    "Communication",
                ],
                impact=[
                    "60+ students taught",
                    "Improved classroom participation",
                    "National curriculum alignment",
                    "6 months of consistent delivery",
                ],
                order=1,
            ),
            dict(
                title="Project Assistant / Support",
                organisation="University of Rajarata, Faculty of Technology",
                duration="6 Months",
                exp_type="University Internship",
                icon="🏛️",
                color="#2a9d8f",
                overview=(
                    "A professional 6-month internship within the Department of Technology, contributing to "
                    "academic administration, research documentation, and faculty support across various projects."
                ),
                responsibilities=[
                    "Assisted the Department of Technology with research documentation, data organisation, and administrative coordination tasks.",
                    "Maintained and updated departmental records, filing systems, and scheduling systems to improve operational workflow efficiency.",
                    "Supported faculty members with correspondence drafting, report preparation, and logistical coordination for departmental events.",
                    "Contributed to academic project support, including literature compilation, data entry, and formatting of research outputs.",
                    "Coordinated with multiple department staff members, developing strong professional communication and interpersonal skills.",
                    "Gained hands-on experience operating within a professional academic institution, understanding the workflow of a university faculty.",
                ],
                skills_applied=[
                    "Research Documentation",
                    "Data Entry",
                    "Administrative Coordination",
                    "Report Writing",
                    "MS Office",
                    "Professional Communication",
                ],
                impact=[
                    "Professional university environment",
                    "Departmental workflow support",
                    "Academic research exposure",
                    "6 months of faculty-level experience",
                ],
                order=2,
            ),
        ]
        for item in items:
            Experience.objects.create(**item)
        self.stdout.write(f"  ✓ {len(items)} experience records created.")

    # ── Skills ─────────────────────────────────────────────────────────────
    def _seed_skills(self):
        if SkillCategory.objects.exists():
            self.stdout.write("  Skills already exist — skipping.")
            return

        # Teaching skills
        teaching = SkillCategory.objects.create(
            name="Teaching Skills",
            icon="🎓",
            color="#c9973a",
            label="Core Competency",
            order=1,
        )
        for i, (name, level) in enumerate(
            [
                ("English Language Teaching (ELT)", 92),
                ("Lesson Planning & Curriculum Design", 88),
                ("Student Assessment & Feedback", 85),
                ("Classroom Management", 87),
                ("Differentiated Instruction", 80),
                ("Academic Writing & Research", 83),
            ],
            1,
        ):
            Skill.objects.create(
                category=teaching, name=name, level=level, skill_type="bar", order=i
            )

        # Computer skills
        computer = SkillCategory.objects.create(
            name="Computer Skills",
            icon="💻",
            color="#2a9d8f",
            label="NVQ Level 4 Certified",
            order=2,
        )
        for i, (name, level) in enumerate(
            [
                ("MS Office (Word, Excel, PowerPoint)", 85),
                ("Google Workspace", 82),
                ("Data Entry & Management", 88),
                ("Digital Communication Tools", 80),
                ("Internet Research", 87),
            ],
            1,
        ):
            Skill.objects.create(
                category=computer, name=name, level=level, skill_type="bar", order=i
            )

        # Soft skills
        soft = SkillCategory.objects.create(
            name="Soft Skills",
            icon="🤝",
            color="#e8b96a",
            label="Interpersonal",
            order=3,
        )
        for i, (name, icon) in enumerate(
            [
                ("Teamwork & Collaboration", "🤝"),
                ("Communication", "💬"),
                ("Time Management", "⏰"),
                ("Adaptability", "🔄"),
                ("Critical Thinking", "💡"),
                ("Empathy", "❤️"),
                ("Organisation", "📋"),
                ("Goal Orientation", "🎯"),
                ("Problem Solving", "🧠"),
                ("Leadership", "🌟"),
            ],
            1,
        ):
            Skill.objects.create(
                category=soft, name=name, icon=icon, skill_type="badge", order=i
            )

        # Languages
        for i, (name, level, proficiency, flag) in enumerate(
            [
                ("Sinhala", 100, "Native Speaker", "🇱🇰"),
                ("English", 88, "Professional Proficiency", "🇬🇧"),
            ],
            1,
        ):
            Language.objects.create(
                name=name, level=level, proficiency=proficiency, flag=flag, order=i
            )

        self.stdout.write("  ✓ Skill categories, skills, and languages created.")

    # ── Portfolio items ────────────────────────────────────────────────────
    def _seed_portfolio(self):
        if PortfolioItem.objects.exists():
            self.stdout.write("  Portfolio items already exist — skipping.")
            return
        items = [
            dict(
                category="lesson_plans",
                icon="📝",
                title="Grade 6 English Lesson: Descriptive Writing",
                description="A structured 50-minute lesson plan focused on developing descriptive writing skills through guided activities, visual prompts, and peer review.",
                tags=["Teaching", "Grade 6", "Writing"],
                color="#c9973a",
                status="Sample",
                order=1,
            ),
            dict(
                category="lesson_plans",
                icon="📝",
                title="Grade 8 Comprehension & Vocabulary Unit",
                description="A three-lesson unit designed to improve reading comprehension and vocabulary acquisition through contextual learning techniques.",
                tags=["Teaching", "Grade 8", "Reading"],
                color="#c9973a",
                status="Sample",
                order=2,
            ),
            dict(
                category="teaching_materials",
                icon="📚",
                title="Vocabulary Flashcard Sets",
                description="Custom-designed flashcard sets for beginner to intermediate learners, covering thematic vocabulary relevant to everyday Sri Lankan contexts.",
                tags=["Resource", "Vocabulary", "Visual"],
                color="#2a9d8f",
                status="Printable",
                order=3,
            ),
            dict(
                category="teaching_materials",
                icon="📚",
                title="Classroom Speaking Activity Booklet",
                description="A compiled booklet of speaking and discussion activities designed to build oral communication confidence in secondary school students.",
                tags=["Speaking", "Activity", "Secondary"],
                color="#2a9d8f",
                status="Activity Book",
                order=4,
            ),
            dict(
                category="academic_projects",
                icon="🎓",
                title="HND Research Paper: Language Acquisition in Sri Lankan Schools",
                description="An academic research paper exploring challenges and strategies in English language acquisition within the Sri Lankan secondary school system.",
                tags=["Research", "HND", "Linguistics"],
                color="#e8b96a",
                status="Academic",
                order=5,
            ),
            dict(
                category="academic_projects",
                icon="🎓",
                title="University Documentation Portfolio",
                description="A compilation of administrative documents, reports, and research outputs produced during the Rajarata University Faculty of Technology internship.",
                tags=["Documentation", "University", "Admin"],
                color="#e8b96a",
                status="Professional",
                order=6,
            ),
            dict(
                category="workshop_ideas",
                icon="💡",
                title="English Communication Skills Workshop Plan",
                description="A full-day workshop plan designed for young adults, covering public speaking, professional writing, and conversational English in a practical format.",
                tags=["Workshop", "Communication", "Adults"],
                color="#8b5cf6",
                status="Workshop",
                order=7,
            ),
            dict(
                category="workshop_ideas",
                icon="💡",
                title='"Speak Up!" Debate and Discussion Series',
                description="A 6-session debate programme for secondary school students, designed to build confidence, critical thinking, and structured argumentation in English.",
                tags=["Debate", "Critical Thinking", "Series"],
                color="#8b5cf6",
                status="Programme",
                order=8,
            ),
        ]
        for item in items:
            PortfolioItem.objects.create(**item)
        self.stdout.write(f"  ✓ {len(items)} portfolio items created.")

    # ── Certifications ─────────────────────────────────────────────────────
    def _seed_certifications(self):
        if Certification.objects.exists():
            self.stdout.write("  Certifications already exist — skipping.")
            return
        certs = [
            dict(
                icon="📖",
                title="Higher National Diploma (HND) in English",
                issuer="SLIATE – Sri Lanka Institute of Advanced Technological Education",
                year="2023",
                category="academic",
                color="#c9973a",
                badge_text="HND",
                description="The highest academic qualification in her current portfolio covering linguistics, literature, communication theory, and English pedagogy at an advanced level.",
                skills=[
                    "English Linguistics",
                    "Literature",
                    "Pedagogy",
                    "Communication Theory",
                ],
                order=1,
            ),
            dict(
                icon="💻",
                title="NVQ Level 4 in Computer Studies",
                issuer="Vocational Training Authority of Sri Lanka",
                year="2022",
                category="technical",
                color="#2a9d8f",
                badge_text="NVQ4",
                description="A nationally recognised NVQ Level 4 in Information Technology, covering computer applications, data management, and digital communication tools.",
                skills=[
                    "MS Office Suite",
                    "Data Management",
                    "Digital Communication",
                    "IT Fundamentals",
                ],
                order=2,
            ),
            dict(
                icon="🏫",
                title="English Teaching Internship Certificate",
                issuer="A/Isipathana Mahavidyalaya",
                year="2023",
                category="professional",
                color="#e8b96a",
                badge_text="CERT",
                description="Formal certificate of completion for a 6-month English teaching internship, awarded upon successful delivery of structured lessons to secondary school students.",
                skills=[
                    "Classroom Teaching",
                    "Lesson Delivery",
                    "Student Assessment",
                    "Curriculum Alignment",
                ],
                order=3,
            ),
            dict(
                icon="🏛️",
                title="Project Internship Certificate",
                issuer="University of Rajarata, Faculty of Technology",
                year="2024",
                category="professional",
                color="#e8b96a",
                badge_text="CERT",
                description="Formal certificate awarded upon completion of a 6-month project assistant internship within the Department of Technology, University of Rajarata.",
                skills=[
                    "Research Support",
                    "Academic Administration",
                    "Documentation",
                    "Faculty Collaboration",
                ],
                order=4,
            ),
            dict(
                icon="📚",
                title="G.C.E. Advanced Level Certificate",
                issuer="Department of Examinations, Sri Lanka",
                year="2020",
                category="academic",
                color="#c9973a",
                badge_text="A/L",
                z_score="1.0350",
                description="Completed the Sri Lankan Advanced Level examinations in the Arts stream with a Z-Score of 1.0350, covering Geography, Political Science, Sinhala, and General English.",
                skills=["Geography", "Political Science", "Sinhala", "General English"],
                order=5,
            ),
            dict(
                icon="🏫",
                title="G.C.E. Ordinary Level Certificate",
                issuer="Department of Examinations, Sri Lanka",
                year="2017",
                category="academic",
                color="#c9973a",
                badge_text="O/L",
                description="Passed 9 subjects at the Ordinary Level with results including an A in Buddhism, and B grades in English and Sinhala.",
                skills=["English", "Sinhala", "Science", "Mathematics", "History"],
                order=6,
            ),
        ]
        for cert in certs:
            Certification.objects.create(**cert)

        futures = [
            dict(
                icon="📘",
                title="CELTA / TEFL Certification",
                description="International English teaching certification to expand global teaching opportunities.",
                order=1,
            ),
            dict(
                icon="🌐",
                title="IELTS Band 8+",
                description="Targeting a high IELTS score to open doors to international academic and professional roles.",
                order=2,
            ),
            dict(
                icon="🎓",
                title="BA in Social Sciences",
                description="Expected completion 2026 — a full undergraduate degree from The Open University of Sri Lanka.",
                order=3,
            ),
        ]
        for f in futures:
            FutureCertification.objects.create(**f)
        self.stdout.write(
            f"  ✓ {len(certs)} certifications + {len(futures)} future certs created."
        )

    # ── Core Values ────────────────────────────────────────────────────────
    def _seed_core_values(self):
        if CoreValue.objects.exists():
            self.stdout.write("  Core values already exist — skipping.")
            return
        values = [
            dict(
                icon="💡",
                title="Curiosity",
                description="A genuine love for language and ideas that fuels every lesson and every conversation.",
                order=1,
            ),
            dict(
                icon="❤️",
                title="Empathy",
                description="Understanding where students come from and meeting them with patience and encouragement.",
                order=2,
            ),
            dict(
                icon="🎯",
                title="Purpose",
                description="Teaching with intention — every activity, every interaction is designed to make a real difference.",
                order=3,
            ),
            dict(
                icon="🌱",
                title="Growth",
                description="Committed to evolving as an educator through continuous learning and reflection.",
                order=4,
            ),
        ]
        for v in values:
            CoreValue.objects.create(**v)
        self.stdout.write(f"  ✓ {len(values)} core values created.")
