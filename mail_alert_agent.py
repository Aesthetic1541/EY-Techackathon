import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_alerts(file_path="validated_providers.csv"):
    df = pd.read_csv(file_path)
    low_conf_df = df[df["Confidence_Score"] < 80]

    if low_conf_df.empty:
        print("✅ All providers have high confidence scores. No alerts needed.")
        return

    # For demo: just print details (no real email sending)
    print(f"⚠️ Found {len(low_conf_df)} providers needing manual review.")
    print(low_conf_df[["Name", "Confidence_Score", "Phone", "Address"]].head())

    # --- OPTIONAL REAL EMAIL FEATURE (for future use) ---
    # To actually send email alerts:
    # 1. Replace sender_email and password with a real account
    # 2. Enable "App Passwords" for Gmail (recommended)
    # 3. Uncomment the code below

    """
    sender_email = "your_email@gmail.com"
    password = "your_app_password"
    receiver_email = "admin_email@example.com"

    subject = "Provider Validation Alert: Low Confidence Providers Found"
    body = f"Hi Team,\n\nThe system found {len(low_conf_df)} providers needing manual review.\nPlease check the dashboard.\n\nBest,\nValidation Agent"

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, password)
            server.send_message(msg)
        print("📧 Email alert sent successfully!")
    except Exception as e:
        print("❌ Error sending email:", e)
    """

if __name__ == "__main__":
    send_alerts()
