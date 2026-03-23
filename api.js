/**
 * src/services/api.js
 *
 * Central API service layer for the Ishara Rashmi portfolio frontend.
 * Add this file to your React project at: src/services/api.js
 *
 * Set REACT_APP_API_URL in:
 *   .env.development  →  http://localhost:8000
 *   .env.production   →  https://your-django-app.railway.app
 */

const BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// ── Generic fetcher ───────────────────────────────────────────────────────────
async function apiFetch(path, options = {}) {
  const res = await fetch(`${BASE_URL}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  });
  const data = await res.json();
  if (!res.ok) throw { status: res.status, data };
  return data;
}

// ── Home ──────────────────────────────────────────────────────────────────────
export const getHomeData = () =>
  apiFetch('/api/portfolio/home/');

// ── About ─────────────────────────────────────────────────────────────────────
export const getAboutData = () =>
  apiFetch('/api/portfolio/about/');

// ── Profile ───────────────────────────────────────────────────────────────────
export const getProfile = () =>
  apiFetch('/api/portfolio/profile/');

// ── Education ─────────────────────────────────────────────────────────────────
export const getEducation = () =>
  apiFetch('/api/portfolio/education/');

// ── Experience ────────────────────────────────────────────────────────────────
export const getExperience = () =>
  apiFetch('/api/portfolio/experience/');

// ── Skills ────────────────────────────────────────────────────────────────────
export const getSkills = () =>
  apiFetch('/api/portfolio/skills/');

// ── Portfolio items ───────────────────────────────────────────────────────────
export const getPortfolioItems = (category = null) => {
  const query = category ? `?category=${category}` : '';
  return apiFetch(`/api/portfolio/items/${query}`);
};

export const getPortfolioCategories = () =>
  apiFetch('/api/portfolio/items/categories/');

// ── Certifications ────────────────────────────────────────────────────────────
export const getCertifications = (category = null) => {
  const query = category ? `?category=${category}` : '';
  return apiFetch(`/api/portfolio/certifications/${query}`);
};

// ── Contact ───────────────────────────────────────────────────────────────────
export const getContactInfo = () =>
  apiFetch('/api/contact/info/');

/**
 * Submit the contact form.
 * @param {{ name: string, email: string, subject: string, message: string }} formData
 * @returns {Promise<{ success: boolean, message: string, id: number }>}
 */
export const submitContactForm = (formData) =>
  apiFetch('/api/contact/', {
    method: 'POST',
    body: JSON.stringify(formData),
  });
