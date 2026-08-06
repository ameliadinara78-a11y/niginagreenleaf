import smtplib
from email.mime.text import MIMEText
from email.header import Header

def test_credentials(label, host, port, user, password, from_email, to_email):
    print(f"\n=== Testing {label} ===")
    print(f"Host: {host}:{port}")
    print(f"User: {user}")
    print(f"From: {from_email}")
    print(f"To: {to_email}")
    
    msg = MIMEText('This is a test message to verify SMTP credentials.', 'plain', 'utf-8')
    msg['Subject'] = Header(f'SMTP Test: {label}', 'utf-8')
    msg['From'] = from_email
    msg['To'] = to_email

    try:
        print("Connecting...")
        server = smtplib.SMTP(host, port, timeout=10)
        server.set_debuglevel(1)
        
        print("Starting TLS...")
        server.starttls()
        
        print("Logging in...")
        server.login(user, password)
        print("Login SUCCESSFUL!")
        
        print("Sending mail...")
        server.sendmail(from_email, [to_email], msg.as_string())
        print("Send SUCCESSFUL!")
        
        server.quit()
        print("Result: OK")
        return True
    except Exception as e:
        print(f"Result: FAILED - {e}")
        return False

if __name__ == "__main__":
    target = "adilet1598@gmail.com"  # Test recipient
    
    # Options from .env
    test_credentials(
        label="Credentials from .env",
        host="connect.smtp.bz",
        port=587,
        user="24greenleaf@inbox.ru",
        password="Xud9HgkB0YyU",
        from_email="info@greenleaf01.ru",
        to_email=target
    )

    # Options from mailersemd.md
    test_credentials(
        label="Credentials from mailersemd.md",
        host="connect.smtp.bz",
        port=587,
        user="mirgulezhe@yandex.ru",
        password="DIkCyzzCE280",
        from_email="info@greenleaf01.ru",  # Sendpulse allows sending from verified domains
        to_email=target
    )
