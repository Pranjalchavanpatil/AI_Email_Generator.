from flask import Flask, render_template, request
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
GENAI_API_KEY = os.getenv("GENAI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=GENAI_API_KEY)
MODEL_NAME = "gemini-2.5-flash"

app = Flask(__name__)

# Function to send HTML email
def send_email(to_email, subject, body):
    try:
        msg = MIMEMultipart()
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = to_email
        msg["Subject"] = subject

        html_body = body.replace("\n", "<br>")
        msg.attach(MIMEText(html_body, "html"))

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()

        return "Email sent successfully!"
    except Exception as e:
        return f"Error sending email: {str(e)}"

# Generate professional leave email using Gemini
def generate_leave_email(manager_name, your_name, leave_dates, user_prompt=""):
    try:
        # Build AI prompt
        prompt = f"Write a professional leave email addressed to {manager_name or 'my manager'}, "
        prompt += f"from {your_name}, requesting leave from {leave_dates}."
        if user_prompt:
            prompt += f" Additional details: {user_prompt}"

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error generating email: {str(e)}"

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    if request.method == "POST":
        manager_email = request.form.get("manager_email", "").strip()
        manager_name = request.form.get("manager_name", "").strip()
        your_name = request.form.get("your_name", "").strip()
        leave_dates = request.form.get("leave_dates", "").strip()
        subject = request.form.get("subject", f"Leave Request ({leave_dates})").strip()
        user_prompt = request.form.get("user_prompt", "").strip()

        if not manager_email or not your_name or not leave_dates:
            message = "Please fill in all required fields!"
        else:
            # Generate email body
            generated_body = generate_leave_email(manager_name, your_name, leave_dates, user_prompt)
            final_body = f"{generated_body}\n\nSincerely,\n{your_name}"

            # Send email
            message = send_email(manager_email, subject, final_body)

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
