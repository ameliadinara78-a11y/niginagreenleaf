from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings

def send_order_confirmation_email(order):
    subject = f'Заказ #{order.id} успешно оформлен - Shop Greenleaf'
    from_email = settings.DEFAULT_FROM_EMAIL
    to = order.email

    context = {
        'order': order,
        'items': order.items.all(),
    }

    html_content = render_to_string('orders/email/order_confirmation.html', context)
    text_content = strip_tags(html_content)

    msg = EmailMultiAlternatives(subject, text_content, from_email, [to])
    msg.attach_alternative(html_content, "text/html")
    
    try:
        msg.send()
    except Exception as e:
        # In production you'd want to log this
        print(f"Error sending email: {e}")

def send_admin_order_notification(order):
    subject = f'Новый заказ #{order.id} - Shop Greenleaf'
    from_email = settings.DEFAULT_FROM_EMAIL
    to = settings.ADMIN_EMAIL

    if not to:
        return

    context = {
        'order': order,
        'items': order.items.all(),
    }

    html_content = render_to_string('orders/email/admin_notification.html', context)
    text_content = strip_tags(html_content)

    msg = EmailMultiAlternatives(subject, text_content, from_email, [to])
    msg.attach_alternative(html_content, "text/html")
    
    try:
        msg.send()
    except Exception as e:
        print(f"Error sending admin email: {e}")

