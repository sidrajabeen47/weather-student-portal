# Weather Student Portal 🌤️🎓

A dynamic Django web app that combines a **Student Portal** with real-time **Weather Tracking**. It fetches live weather data via an API and saves your search history inside a **MySQL database**! 🚀

---

## 🛠️ Tech Stack & Features
* **Backend:** Django (Python) 🐍
* **Database:** MySQL 🗄️
* **API:** Live WeatherAPI / OpenWeather 🌤️
* **Frontend:** Bootstrap, HTML5, CSS3 🎨

### ✨ Key Features
* 👤 **Student Workspace:** View and manage student portal profiles.
* 🔍 **Live Weather Search:** Get instant temp, humidity, and wind updates for any city.
* 💾 **Persistent Logs:** Automated tracking that saves every search history into MySQL.
* 🔒 **Admin Control:** Secure Django Admin panel to manage records on the go.

---

## ⚙️ Quick Setup Guide

### 1. Database Setup 🗄️
Create a schema in **MySQL Workbench**:
```sql
CREATE DATABASE student_portal;

Update your credentials in weather_project/settings.py:
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'student_portal',
        'USER': 'root',
        'PASSWORD': 'YOUR_MYSQL_PASSWORD',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
2. Run the App 🏃‍♂️
Open your terminal and execute these commands:
# Activate virtual environment 💻
.\env\Scripts\activate

# Install requirements 📦
pip install django mysqlclient requests

# Apply database migrations ⚙️
python manage.py migrate

# Create admin login account 🔑
python manage.py createsuperuser

# Boot up the server! 🚀
python manage.py runserver
Open http://127.0.0.1:8000/weather/ in your browser and explore! 🌐
---
### 📤 Push to GitHub:
Save the file, then run this in your VS Code terminal to update your repository:
```powershell
git add README.md
git commit -m "Docs: Update README with emojis ✨"
git push origin main
