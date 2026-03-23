# Ishara Rashmi — Portfolio Backend (Django REST API)

A fully decoupled Django REST API backend for the Ishara Rashmi portfolio website.
The React frontend is hosted on Vercel; this backend is hosted separately on Railway or Render.

---

## 📁 Project Structure

```
ishara-backend/
├── core/                   # Django project settings & URLs
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── portfolio/              # All portfolio data (education, experience, skills, etc.)
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── management/commands/seed_data.py
├── contact/                # Contact form handling + email
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── manage.py
├── requirements.txt
├── Procfile                # Railway / Heroku deployment
├── railway.json
├── render.yaml
└── .env.example
```

---

## 🚀 Local Development Setup

### 1. Clone & create virtual environment
```bash
git clone <your-repo>
cd ishara-backend
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment
```bash
cp .env.example .env
# Edit .env with your values
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Seed the database with portfolio data
```bash
python manage.py seed_data
# To reset and re-seed:
python manage.py seed_data --reset
```

### 6. Create a superuser for the admin panel
```bash
python manage.py createsuperuser
```

### 7. Start the development server
```bash
python manage.py runserver
```

API is now live at: `http://localhost:8000`
Admin panel at: `http://localhost:8000/admin/`

---

## 🌐 API Endpoints

| Method | Endpoint                            | Description                        |
|--------|-------------------------------------|------------------------------------|
| GET    | `/`                                 | Health check                       |
| GET    | `/api/portfolio/home/`              | Home page summary + stats          |
| GET    | `/api/portfolio/profile/`           | Full profile details               |
| GET    | `/api/portfolio/about/`             | About page (profile + values + testimonials) |
| GET    | `/api/portfolio/education/`         | All education records              |
| GET    | `/api/portfolio/experience/`        | All experience records             |
| GET    | `/api/portfolio/skills/`            | Skill categories + languages       |
| GET    | `/api/portfolio/items/`             | Portfolio items (all categories)   |
| GET    | `/api/portfolio/items/?category=X`  | Portfolio items filtered by category |
| GET    | `/api/portfolio/items/categories/`  | Available category options         |
| GET    | `/api/portfolio/certifications/`    | Certifications + future certs      |
| POST   | `/api/contact/`                     | Submit contact form                |
| GET    | `/api/contact/info/`                | Public contact information         |

---

## 📧 Contact Form POST Body
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "subject": "Teaching Opportunity",
  "message": "Hello Ishara, I would like to..."
}
```

**Success Response (201):**
```json
{
  "success": true,
  "message": "Thank you, John! Your message has been received.",
  "id": 1
}
```

---

## 🚢 Deploy to Railway

1. Push your code to GitHub
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. Add a **PostgreSQL** plugin to your project
4. Set these environment variables in Railway dashboard:

```
SECRET_KEY          = <generate a strong random key>
DEBUG               = False
ALLOWED_HOSTS       = your-app.railway.app
DATABASE_URL        = (auto-set by Railway PostgreSQL plugin)
CORS_ALLOWED_ORIGINS = https://your-app.vercel.app
EMAIL_BACKEND       = django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST_USER     = ishararashmi2000@gmail.com
EMAIL_HOST_PASSWORD = <Gmail App Password>
CONTACT_RECIPIENT_EMAIL = ishararashmi2000@gmail.com
```

5. Railway will auto-run migrations via the `Procfile` release command.
6. Run seed data once via Railway's console: `python manage.py seed_data`

---

## 🔧 Connect React Frontend (Vercel)

In your React project root, create `.env.production`:
```
REACT_APP_API_URL=https://your-django-app.railway.app
```

In **Vercel Dashboard → Project → Settings → Environment Variables**, add:
```
REACT_APP_API_URL = https://your-django-app.railway.app
```

In your React `src/services/api.js`:
```javascript
const BASE_URL = process.env.REACT_APP_API_URL;

export const getHomeData     = () => fetch(`${BASE_URL}/api/portfolio/home/`).then(r => r.json());
export const getAboutData    = () => fetch(`${BASE_URL}/api/portfolio/about/`).then(r => r.json());
export const getEducation    = () => fetch(`${BASE_URL}/api/portfolio/education/`).then(r => r.json());
export const getExperience   = () => fetch(`${BASE_URL}/api/portfolio/experience/`).then(r => r.json());
export const getSkills       = () => fetch(`${BASE_URL}/api/portfolio/skills/`).then(r => r.json());
export const getPortfolio    = (cat) => fetch(`${BASE_URL}/api/portfolio/items/${cat ? `?category=${cat}` : ''}`).then(r => r.json());
export const getCertifications = () => fetch(`${BASE_URL}/api/portfolio/certifications/`).then(r => r.json());
export const submitContact   = (data) => fetch(`${BASE_URL}/api/contact/`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(data),
}).then(r => r.json());
```

---

## 🔑 Gmail App Password Setup

For email sending to work you need a Gmail App Password (not your normal password):

1. Go to Google Account → Security → 2-Step Verification → App Passwords
2. Create a new app password for "Mail"
3. Copy the 16-character password into `EMAIL_HOST_PASSWORD` in your `.env`

---

## 🛠️ Admin Panel

Visit `/admin/` with your superuser credentials to:
- Edit profile, bio, and contact details
- Add/edit/reorder education records
- Manage experience entries
- Update skill levels
- Add portfolio items with file uploads
- View all contact form submissions
- Change message status (New → Read → Replied)
