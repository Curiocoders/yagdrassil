# Importing library
import os
import smtplib
from dotenv import load_dotenv
from email.message import EmailMessage
from flask import Flask, request, jsonify, render_template, redirect, flash, url_for


# Flask app initialisation
website = Flask('Assistify Website', template_folder='templates', static_folder='assets')
website.secret_key = os.getenv("FLASK_SECRET_KEY")

# Email reply template
email_subject = 'Clara initialized. You’re in the queue.'

email_body = """
Hi Builder,

Thanks for signing up for the Clara waitlist.

Clara is being built to take on the operational work most people don’t enjoy—coordination, follow-ups, reviews, and context management—so you can focus on higher-value decisions.

Beyond execution, Clara also works as a thinking partner. It analyzes patterns across your workflows, predicts what’s likely to happen next, and recommends decisions that help you get the most out of your time and effort.

We’re rolling access out carefully to ensure Clara fits naturally into real work. You’ll hear from us as your spot opens up.

No noise. No spam. Just steady progress.

— Clara
Assistify | Your digital twin at work
"""

# Index page
@website.route('/')
def index():
    return render_template('index.html')

# Waitlist page
@website.route('/product')
def waitlist():
    return render_template('ai-chatbot.html')

# Sending confirmation mail
def send_confirmation_email(email: str, email_subject: str, email_body: str):
    msg = EmailMessage()
    msg["Subject"] = email_subject
    msg["From"] = os.getenv("FROM_EMAIL", os.getenv("SMTP_USER"))
    msg["To"] = email
    msg.set_content(email_body)
    print(msg["To"])

    host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    port = int(os.getenv("SMTP_PORT", "587"))
    user = os.getenv("SMTP_USER")
    pwd  = os.getenv("SMTP_PASS")

    with smtplib.SMTP(host, port) as s:
        s.ehlo()
        s.starttls()
        s.ehlo()
        s.login(user, pwd)
        s.send_message(msg)



@website.post("/mail_confirmation")
def contact_submit():
    name = request.form.get("author-name", "").strip()
    phone = request.form.get("author-phone", "").strip()
    email = request.form.get("author-email", "").strip()
    company = request.form.get("author-company", "").strip()
    message = request.form.get("author-message", "").strip()
    print(f'name: {name}, phone: {phone}, email: {email}, company: {company}')

    try:
        send_confirmation_email(email, email_subject, email_body)
        print("Submitted successfully. Confirmation email sent.")
    except Exception as e:
        # Keep this minimal; check server logs for details
        print("Submitted, but email failed to send. Please try again later.")

    # return jsonify({"success": True, "message": "Submitted successfully."})
    return redirect(url_for("index"))


# Running the flask application
if __name__ == '__main__':
    website.run(debug=True)
