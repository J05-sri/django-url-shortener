# 🔗 Enterprise URL Optimizer

A clean, fast, and scalable Django-based web application that converts long, unwieldy URLs into compact, shareable short links with real-time click tracking analytics.

---

## ✨ Features

* **URL Shortening Engine:** Generates secure, collision-safe 6-character short codes using Python's `secrets` module.
* **Instant Redirection:** Smoothly routes short codes (`/<code>/`) directly to target destinations using HTTP 302 redirects.
* **Click Analytics Counter:** Automatically increments and logs live click counts every time a short URL is accessed.
* **Duplicate Prevention:** Utilizes `get_or_create` logic to prevent redundant database entries for existing URLs.
* **Activity Logs Dashboard:** Displays a history table of the 5 most recently created short links directly on the dashboard.
* **Responsive UI:** Clean, modern CSS styling designed for both desktop and mobile viewports.

---

## 🛠️ Tech Stack

* **Backend:** Python 3.13, Django 6.0
* **Database:** SQLite3
* **Frontend:** HTML5, Modern CSS, Django Templating Engine
* **Version Control:** Git, GitHub

---

## 🚀 Getting Started

Follow these instructions to run the project locally on your machine.

### Prerequisites

Make sure you have Python installed on your system:
```bash
python --version
1. Clone the Repository
Bash
git clone [https://github.com/J05-sri/django-url-shortener.git](https://github.com/J05-sri/django-url-shortener.git)
cd django-url-shortener
2. Set Up Virtual Environment
Windows:

Bash
python -m venv venv
venv\Scripts\activate
macOS/Linux:

Bash
python3 -m venv venv
source venv/bin/activate
3. Install Dependencies
Bash
pip install django
4. Run Migrations
Bash
python manage.py makemigrations shortener
python manage.py migrate
5. Start the Development Server
Bash
python manage.py runserver
Navigate to http://127.0.0.1:8000/ in your web browser to view the application live! 🎉

📁 Directory Structure
Plaintext
django_shortener/
├── shortener/                # URL Shortener App
│   ├── migrations/           # Database Migration History
│   ├── templates/            # HTML Templates
│   │   └── shortener/
│   │       └── index.html
│   ├── admin.py
│   ├── models.py             # ShortURL Model Data Schema
│   ├── urls.py               # App Routing Logic
│   └── views.py              # Shortening & Redirect Logic
├── url_project/              # Core Django Project Configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── db.sqlite3                # Local Database (Git-Ignored)
├── manage.py                 # Django Command-line Utility
└── README.md
📝 License
This project is open-source and available under the MIT License.
