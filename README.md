# AI English Learning Assistant

## Project Information

- Student: Yalaltbat Ochirkhuyag
- Project: APL Week 49
- Category: Generative AI and Cloud Deployment

## 1. Introduction

AI English Learning Assistant is a web application that helps
users improve their English skills using generative artificial
intelligence.

The main purpose of this project was to develop a functional
AI-powered application and deploy it to AWS using DevOps tools.

## 2. Research and Planning

Before developing the application, I researched:

- Generative AI and large language models
- Google Gemini API
- Python Flask web development
- API integration and environment variables
- AWS EC2 cloud infrastructure
- Terraform Infrastructure as Code
- Nginx reverse proxy
- Gunicorn and systemd
- Software testing and security

I selected an English learning application because AI can
provide personalised explanations, vocabulary and examples.

## 3. Application Features

### Grammar Correction

- Corrects grammar and spelling mistakes.
- Explains grammar rules in simple English.
- Provides additional example sentences.

### Vocabulary Builder

- Explains words and topics.
- Provides definitions and synonyms.
- Generates IELTS-related vocabulary and examples.

### IELTS Speaking Practice

- Generates IELTS practice questions.
- Provides feedback on written practice answers.
- Generates sample answers aimed at Band 7.

This feature is text-based and does not evaluate pronunciation.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML | Website structure |
| CSS | User interface design |
| Google Gemini API | Generative AI |
| Markdown | AI response formatting |
| Bleach | HTML sanitisation |
| Git and GitHub | Version control |
| Terraform | Infrastructure as Code |
| AWS EC2 | Cloud hosting |
| Amazon Linux 2023 | Server operating system |
| Nginx | Reverse proxy |
| Gunicorn | WSGI application server |
| systemd | Service management |
| unittest | Automated testing |

## 5. System Architecture

    User / Web Browser
            |
            v
    AWS EC2 - Stockholm Region
            |
            v
    Nginx - Port 80
            |
            v
    Gunicorn - Port 8000
            |
            v
    Python Flask Application
            |
            v
    Google Gemini API

The user submits text through the web interface.
Nginx forwards the request to Gunicorn.
Flask creates a prompt and sends it to the Gemini API.
The AI response is formatted and displayed on the website.

## 6. Project Structure

    ai-english-assistant/
    |-- app.py
    |-- test_ai.py
    |-- test_app.py
    |-- requirements.txt
    |-- .env.example
    |-- .gitignore
    |-- README.md
    |-- templates/
    |   |-- index.html
    |-- static/
    |   |-- style.css
    |-- terraform/
        |-- main.tf
        |-- .terraform.lock.hcl

## 7. Local Installation

Clone the repository:

    git clone https://github.com/Yalalt27/ai-english-assistant.git
    cd ai-english-assistant

Create a virtual environment:

    python3 -m venv venv
    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Create an environment file:

    cp .env.example .env
    chmod 600 .env

Add your own Gemini API key to the .env file.

Start the application:

    python app.py

Open the following address in a browser:

    http://127.0.0.1:5000

## 8. AWS Deployment

The application was deployed to AWS using Terraform.

Infrastructure configuration:

- Region: eu-north-1 (Stockholm)
- Instance type: t3.micro
- Operating system: Amazon Linux 2023
- Storage: 8 GB encrypted gp3
- SSH: Restricted to the administrator's IP address
- HTTP: Port 80
- Instance metadata: IMDSv2 required

Terraform commands:

    terraform init
    terraform validate
    terraform plan
    terraform apply

After creating the EC2 instance, I installed Python 3.13,
Git and Nginx. I cloned the GitHub repository and installed
the application dependencies.

Gunicorn runs the Flask application as a systemd service.
Nginx forwards HTTP requests to Gunicorn.

## 9. Testing

| Test | Result |
|---|---|
| Grammar correction | Passed |
| Vocabulary builder | Passed |
| IELTS speaking practice | Passed |
| Empty input validation | Passed |
| Invalid learning mode | Passed |
| Maximum input length | Passed |
| Simulated API error handling | Passed |
| Responsive design - local test | Passed |
| HTML sanitisation | Passed |
| AWS automated tests - 4 tests | Passed |
| Gunicorn HTTP connection | Passed |
| Nginx reverse proxy | Passed |
| AWS Grammar Correction | Passed |
| AWS Vocabulary Builder | Passed |
| AWS IELTS Speaking Practice | Passed |

Automated testing command:

    python test_app.py

AWS automated test result:

    Ran 4 tests in 0.029s
    OK

## 10. Security Measures

- API key stored in a private environment file.
- Sensitive files excluded from GitHub.
- SSH access restricted by IP address.
- Encrypted AWS storage.
- HTML sanitisation using Bleach.
- Input length limited to 3000 characters.
- API error handling.
- Nginx request rate limiting configured.
- Gunicorn accessible only through localhost.

## 11. Problems and Solutions

### API Key Configuration

Problem:
The environment file was initially formatted incorrectly.

Solution:
I corrected the environment variable configuration and
verified that the API key could be loaded without exposing it.

### GitHub Authentication

Problem:
GitHub SSH authentication initially failed.

Solution:
I loaded my SSH key into the SSH agent and successfully
authenticated with GitHub.

### Python Version

Problem:
Amazon Linux used Python 3.9 by default, while the local
development environment used Python 3.14.

Solution:
I installed Python 3.13 on the AWS server and successfully
installed the project dependencies.

### Server Deployment

Problem:
The application needed to continue running after closing
the SSH connection.

Solution:
I configured Gunicorn as a systemd service and used Nginx
as a reverse proxy.

## 12. Limitations and Future Improvements

- Add HTTPS encryption.
- Add user authentication.
- Verify rate limiting through additional tests.
- Configure API usage and cost controls.
- Add learning history and progress tracking.
- Add speech recognition and pronunciation feedback.
- Automate deployment using CI/CD.
- Improve automated test coverage.

The current application is an educational demonstration,
not a production-ready public service.

## 13. Conclusion

During this project, I developed a functional web application
that integrates generative AI with cloud infrastructure.

I improved my knowledge of Python, Flask, API integration,
software testing, Linux, Git, Terraform and AWS.

The project demonstrates the complete process of developing,
testing and deploying an AI-powered web application.

## 14. GitHub Repository

https://github.com/Yalalt27/ai-english-assistant

## Author

Yalaltbat Ochirkhuyag
