
import os
from decouple import Config, RepositoryEnv
import smtplib
from email.mime.text import MIMEText
from email.header import Header

# Load .env
env_path = os.path.join(os.getcwd(), '.env')
config = Config(RepositoryEnv(env_path))

def test_email_sending(target_email):
    results = []
    results.append(f"Target: {target_email}")
    
    host = config('EMAIL_HOST')
    port = config('EMAIL_PORT', cast=int)
    user = config('EMAIL_HOST_USER')
    password = config('EMAIL_HOST_PASSWORD')
    from_email = config('DEFAULT_FROM_EMAIL')
    
    results.append(f"From: {from_email}")

    msg = MIMEText('Test from shopgreenleaf', 'plain', 'utf-8')
    msg['Subject'] = Header('Diagnostic Test Email', 'utf-8')
    msg['From'] = from_email
    msg['To'] = target_email

    try:
        results.append(f"Connecting to {host}:{port}...")
        server = smtplib.SMTP(host, port, timeout=15)
        server.starttls()
        results.append(f"Logging in as {user}...")
        server.login(user, password)
        results.append(f"Sending message...")
        server.sendmail(from_email, [target_email], msg.as_string())
        server.quit()
        results.append("SUCCESS")
    except Exception as e:
        results.append(f"FAILURE: {str(e)}")
    
    with open('email_result.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(results))

if __name__ == "__main__":
    test_email_sending('adilet1598@gmail.com')
