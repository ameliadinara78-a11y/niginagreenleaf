"""
Скрипт диагностики для запуска внутри Docker контейнера:
  docker-compose exec web python docker_diagnose.py
"""
import os, sys, django, traceback

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.conf import settings

PASS = "✅"
FAIL = "❌"

def section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print('='*60)

# ── 1. Проверка БД ─────────────────────────────────────────────
section("1. Проверка соединения с БД")
try:
    from django.db import connection
    cursor = connection.cursor()
    cursor.execute("SELECT 1")
    print(f"{PASS} Соединение с БД установлено")
    
    from apps.orders.models import Order
    count = Order.objects.count()
    print(f"{PASS} Заказов в БД: {count}")
except Exception:
    print(f"{FAIL} ОШИБКА:")
    traceback.print_exc()

# ── 2. Проверка настроек email ─────────────────────────────────
section("2. Настройки email")
print(f"EMAIL_BACKEND      : {settings.EMAIL_BACKEND}")
print(f"EMAIL_HOST         : {settings.EMAIL_HOST}")
print(f"EMAIL_PORT         : {settings.EMAIL_PORT}")
print(f"EMAIL_HOST_USER    : {settings.EMAIL_HOST_USER}")
print(f"EMAIL_USE_TLS      : {settings.EMAIL_USE_TLS}")
print(f"DEFAULT_FROM_EMAIL : {settings.DEFAULT_FROM_EMAIL}")
print(f"ADMIN_EMAIL        : {settings.ADMIN_EMAIL}")

# ── 3. Проверка SMTP соединения ────────────────────────────────
section("3. Тест SMTP соединения")
if 'smtp' in settings.EMAIL_BACKEND.lower():
    import smtplib
    try:
        print(f"Подключение к {settings.EMAIL_HOST}:{settings.EMAIL_PORT}...")
        server = smtplib.SMTP(settings.EMAIL_HOST, settings.EMAIL_PORT, timeout=10)
        if settings.EMAIL_USE_TLS:
            server.starttls()
        server.login(settings.EMAIL_HOST_USER, settings.EMAIL_HOST_PASSWORD)
        server.quit()
        print(f"{PASS} SMTP соединение успешно!")
    except Exception as e:
        print(f"{FAIL} ОШИБКА SMTP: {e}")
        print("  Для временного отключения SMTP добавьте в .env:")
        print("  EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend")
else:
    print(f"{PASS} SMTP backend не используется ({settings.EMAIL_BACKEND})")

# ── 4. Рендеринг email шаблонов ────────────────────────────────
section("4. Проверка email шаблонов")
try:
    from apps.orders.models import Order
    order = Order.objects.last()
    if order:
        from django.template.loader import render_to_string
        ctx = {'order': order, 'items': order.items.all()}
        
        html1 = render_to_string('orders/email/order_confirmation.html', ctx)
        print(f"{PASS} order_confirmation.html отрендерен ({len(html1)} bytes)")
        
        html2 = render_to_string('orders/email/admin_notification.html', ctx)
        print(f"{PASS} admin_notification.html отрендерен ({len(html2)} bytes)")
    else:
        print("⚠️  Нет заказов для проверки шаблонов — оформите тестовый заказ")
except Exception:
    print(f"{FAIL} ОШИБКА рендеринга шаблона:")
    traceback.print_exc()

# ── 5. Полный тест отправки email ──────────────────────────────
section("5. Тест отправки email")
try:
    from apps.orders.models import Order
    order = Order.objects.last()
    if order:
        from apps.orders.emails import send_order_confirmation_email, send_admin_order_notification
        print(f"Отправка подтверждения заказа #{order.id} на {order.email}...")
        send_order_confirmation_email(order)
        print(f"{PASS} send_order_confirmation_email выполнена без исключений")
        
        print(f"Отправка уведомления администратору на {settings.ADMIN_EMAIL}...")
        send_admin_order_notification(order)
        print(f"{PASS} send_admin_order_notification выполнена без исключений")
        
        if 'smtp' in settings.EMAIL_BACKEND.lower():
            print("⚠️  Если письма не пришли — проблема в SMTP (но checkout теперь не падает)")
        else:
            print("ℹ️  Backend = console, письма выводятся только в логи контейнера")
    else:
        print("⚠️  Нет заказов — пропуск")
except Exception:
    print(f"{FAIL} ОШИБКА:")
    traceback.print_exc()

section("Диагностика завершена")
