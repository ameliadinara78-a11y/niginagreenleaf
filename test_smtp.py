import smtplib
from email.mime.text import MIMEText

def test_smtp():
    host = "smtp.mailersend.net"
    port = 2525
    user = "MS_ybOShP@test-86org8edmk0gew13.mlsender.net"
    password = "mssp.fWrlfWN.jpzkmgq28myg059v.Gt46xVA"
    
    msg = MIMEText("Test connection from Antigravity")
    msg['Subject'] = "SMTP Test"
    msg['From'] = "no-reply@test-86org8edmk0gew13.mlsender.net"
    msg['To'] = "MS_ybOShP@test-86org8edmk0gew13.mlsender.net" # Sending to self for test

    try:
        print(f"Connecting to {host}:{port}...")
        server = smtplib.SMTP(host, port)
        server.starttls()
        print(f"Logging in as {user}...")
        server.login(user, password)
        print("Login successful!")
        # server.send_message(msg) # Commented out to avoid sending spam, login is enough to verify credentials
        server.quit()
        print("SMTP Test passed!")
    except Exception as e:
        print(f"SMTP Test failed: {e}")

if __name__ == "__main__":
    test_smtp()
