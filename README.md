# AI Email Generator

A simple Python project to automatically generate and send emails using AI (Google Gemini API).

## Features
- Generate email content using AI.
- Automatically send emails via your Gmail account.
- Easy setup with `.env` for secure credentials.

## Installation

1. **Clone the repository:**
```bash
git clone https://github.com/Pranjalchavanpatil/AI_Email_Generator.git
cd AI_Email_GeneratorCreate a virtual environment (optional but recommended):

python -m venv venv


Activate the virtual environment:

**Windows: venv\Scripts\activate**

Mac/Linux: source venv/bin/activate

**Install required packages:**

pip install -r requirements.txt


**Setup environment variables**

Rename .env.example to .env

Open .env and add your credentials:

EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_email_password
GOOGLE_API_KEY=your_gemini_api_key


**Important: Never share your .env file or commit it to GitHub.**

Usage

Run the main script to generate and send an email:

python main.py


**Follow the prompts to enter the subject and recipient email.**

The AI will generate the email content and send it automatically.

Security Notes

Keep your .env file private.

Do not push .env to GitHub.

Use .gitignore to exclude .env.

Contributing

Fork the repository

Make your changes

Create a pull request
