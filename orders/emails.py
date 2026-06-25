from django.conf import settings
from django.core.mail import EmailMessage
from django.template.loader import render_to_string

def send_order_notification(order):
    body = render_to_string('orders/email_order.txt', {'order': order})
    msg = EmailMessage(
        subject=f'[NovaShop] New order {order.reference}',
        body=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.ORDER_NOTIFICATION_EMAIL],
        reply_to=[order.email],
    )
    msg.send(fail_silently=False)
