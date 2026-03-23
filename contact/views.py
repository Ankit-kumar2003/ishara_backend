from django.conf import settings
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils import timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import ContactMessage
from .serializers import ContactMessageSerializer


def _get_client_ip(request):
    """Extract real client IP, accounting for proxies."""
    x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded:
        return x_forwarded.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')


@api_view(['POST'])
def send_contact_message(request):
    """
    POST /api/contact/
    Body: { name, email, subject, message }

    1. Validates the form data
    2. Saves the message to the database
    3. Sends a notification email to Ishara
    4. Sends a confirmation email to the sender
    5. Returns success / error response
    """
    serializer = ContactMessageSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            {'success': False, 'errors': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Save to DB
    msg = serializer.save(
        ip_address=_get_client_ip(request),
        user_agent=request.META.get('HTTP_USER_AGENT', '')[:500],
    )

    # ── Email to Ishara (notification) ──────────────────────────────────────
    notification_subject = f"📬 New Portfolio Message from {msg.name}"
    notification_body = (
        f"You have a new message from your portfolio website.\n\n"
        f"Name:    {msg.name}\n"
        f"Email:   {msg.email}\n"
        f"Subject: {msg.subject or '(no subject)'}\n\n"
        f"Message:\n{msg.message}\n\n"
        f"──────────────────\n"
        f"Received: {msg.created_at.strftime('%d %B %Y, %H:%M')} (Sri Lanka Time)\n"
        f"Reply directly to: {msg.email}"
    )
    try:
        send_mail(
            subject      = notification_subject,
            message      = notification_body,
            from_email   = settings.DEFAULT_FROM_EMAIL,
            recipient_list = [settings.CONTACT_RECIPIENT_EMAIL],
            fail_silently  = False,
        )
    except Exception:
        # Don't fail the request if email sending fails
        pass

    # ── Confirmation email to sender ─────────────────────────────────────────
    confirmation_body = (
        f"Hi {msg.name},\n\n"
        f"Thank you for reaching out! I've received your message and will get back to you "
        f"within 1–2 working days.\n\n"
        f"Here's a copy of what you sent:\n\n"
        f"Subject: {msg.subject or '(no subject)'}\n"
        f"Message: {msg.message}\n\n"
        f"Warm regards,\n"
        f"Ishara Rashmi\n"
        f"English Educator | Medawachchiya, Sri Lanka\n"
        f"📧 ishararashmi2000@gmail.com\n"
        f"📞 077 323 4899"
    )
    try:
        send_mail(
            subject        = "✅ Message received — Ishara Rashmi Portfolio",
            message        = confirmation_body,
            from_email     = settings.DEFAULT_FROM_EMAIL,
            recipient_list = [msg.email],
            fail_silently  = True,
        )
    except Exception:
        pass

    return Response(
        {
            'success': True,
            'message': f"Thank you, {msg.name}! Your message has been received. I'll be in touch soon.",
            'id': msg.id,
        },
        status=status.HTTP_201_CREATED
    )


@api_view(['GET'])
def contact_info(request):
    """
    GET /api/contact/info/
    Returns public contact information for the Contact page.
    Avoids hardcoding contact details in the React frontend.
    """
    return Response({
        'email':             settings.CONTACT_RECIPIENT_EMAIL,
        'phone':             '077 323 4899',
        'location':          'No. 35, Isinbassagama, Medawachchiya, Sri Lanka',
        'availability':      'Mon – Fri, 9am – 5pm (IST)',
        'open_to': [
            'Teaching positions (schools & institutions)',
            'English tutoring (individual & group)',
            'Content development & curriculum design',
            'Academic project collaboration',
            'Volunteer & community education',
        ],
    })
