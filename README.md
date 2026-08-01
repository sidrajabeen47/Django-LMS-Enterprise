# 🎓 Django LMS Enterprise

A full-featured **Learning Management System (LMS)** built with Python and Django. This platform provides robust course management, user tracking, enrollment workflows, interactive quizzes, and automated certificate generation.

---

## 🚀 Features

* **User Authentication & Roles:** Secure student and instructor registration, login, and access control.
* **Course & Lesson Management:** Create, organize, and navigate through structured courses and multimedia lessons.
* **Interactive Quizzes & Assessments:** Test knowledge retention with dynamic questions and automated score evaluations.
* **Progress Tracking & Certificates:** Real-time enrollment progress tracking with automatic certificate generation upon course completion.
* **Admin Dashboard:** Powerful Django administrative control panel for managing users, courses, options, and data.

---

## 🛠️ Tech Stack

* **Backend:** Python, Django, Django REST Framework (DRF)
* **Database:** SQLite (Development) / PostgreSQL-ready
* **Deployment:** Render (`gunicorn`, WhiteNoise)

---

## 🌐 Live Demo & Endpoints

* **Live Web App:** [View Live Application](https://your-render-app-url.onrender.com) *(Update with your live Render link)*
* **Admin Dashboard:** `/admin/`
* **API Endpoints:** `/api/`

---

## ⚙️ Local Installation & Setup

Follow these steps to set up and run the project locally on your machine:

### 1. Clone the Repository
```bash
git clone [https://github.com/sidrajabeen47/Django-LMS-Enterprise.git](https://github.com/sidrajabeen47/Django-LMS-Enterprise.git)
cd Django-LMS-Enterprise

2. Create and Activate a Virtual Environment
Bash
python -m venv env
# On Windows:
env\Scripts\activate
# On macOS/Linux:
source env/bin/activate
3. Install Dependencies
Bash
pip install -r requirements.txt
4. Run Database Migrations
Bash
python manage.py makemigrations
python manage.py migrate
5. Create a Superuser (for Admin Access)
Bash
python manage.py createsuperuser
6. Run the Development Server
Bash
python manage.py runserver
Open your browser and navigate to http://127.0.0.1:8000/.
📂 Project Structure
Plaintext
LMS/
│
├── courses/         # Course content, lessons, quizzes, and views
├── lms_core/        # Project settings, wsgi, and main URL routing
├── media/           # User-uploaded files and media assets
├── registration/    # User authentication and profile views
├── templates/       # HTML frontend templates (certificates, classrooms, etc.)
├── manage.py        # Django project management script
├── build.sh         # Render build script
└── requirements.txt # Project Python dependencies
