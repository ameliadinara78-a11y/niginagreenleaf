from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

def send_order_confirmation_email(order):
    try:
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
        msg.send()
    except BaseException as e:
        logger.exception("Error sending order confirmation email for order %s: %s", order.id, e)

def send_admin_order_notification(order):
    try:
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
        msg.send()
    except BaseException as e:
        logger.exception("Error sending admin order notification email for order %s: %s", order.id, e)

