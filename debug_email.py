import os
import smtplib
from email.mime.text import MIMEText
from email.header import Header
from decouple import Config, RepositoryEnv

# Load .env
env_path = os.path.join(os.getcwd(), '.env')
config = Config(RepositoryEnv(env_path))

def test_email_sending(target_email):
    print(f"--- Diagnostic Email Test ---")
    print(f"Target: {target_email}")
    
    host = config('EMAIL_HOST')
    port = config('EMAIL_PORT', cast=int)
    user = config('EMAIL_HOST_USER')
    password = config('EMAIL_HOST_PASSWORD')
    from_email = config('DEFAULT_FROM_EMAIL')

    msg = MIMEText('This is a test message from Shop Greenleaf diagnostic script.', 'plain', 'utf-8')
    msg['Subject'] = Header('Diagnostic Test Email', 'utf-8')
    msg['From'] = from_email
    msg['To'] = target_email

    try:
        print(f"Connecting to {host}:{port}...")
        server = smtplib.SMTP(host, port, timeout=10)
        server.set_debuglevel(1)  # Turn on detailed SMTP logs
        
        print("Starting TLS...")
        server.starttls()
        
        print(f"Logging in as {user}...")
        server.login(user, password)
        
        print(f"Sending message to {target_email}...")
        server.sendmail(from_email, [target_email], msg.as_string())
        
        server.quit()
        print("\nSUCCESS: Email was accepted by the SMTP server.")
    except Exception as e:
        print(f"\nFAILURE: {str(e)}")

if __name__ == "__main__":
    # Test with a common public address to see the error
    test_email_sending('adilet1598@gmail.com')
