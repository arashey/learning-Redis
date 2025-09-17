# Django + Redis Page View Counter

This is a simple **Django project with Redis integration** that demonstrates how to implement a page view counter.  
Every time you refresh the page, the counter stored in Redis will increase by one.

---

## 🚀 Features
- Django-based web project
- Redis as an in-memory database
- Page view counter stored and updated in Redis
- Simple setup, great for beginners to understand Django + Redis

---

## 🛠 Requirements
- Python 3.10+
- Django 5.x
- Redis server (running on localhost:6379)
- redis-py library

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Create a virtual environment
```bash
python3 -m venv env
source env/bin/activate   # On Linux/Mac
env\Scripts\activate    # On Windows (PowerShell)
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Install and run Redis (Ubuntu/WSL)
```bash
sudo apt update
sudo apt install redis-server -y
sudo service redis-server start
```

### 5. Configure settings
In `settings.py`, the Redis client is defined as:
```python
import redis
REDIS_CLIENT = redis.StrictRedis(host="localhost", port=6379, db=0)
```

### 6. Run Django server
```bash
python manage.py runserver
```
Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

---

## 🧪 Testing with Redis CLI
Start Redis CLI:
```bash
redis-cli
```
Check the value of the counter:
```bash
GET page_views
```
Increase manually:
```bash
INCR page_views
```

---

## 📂 Project Structure
```
project/
│── app/
│   └── views.py   # Contains the Redis page view counter
│── project/
│   └── settings.py
│── manage.py
│── requirements.txt
│── README.md
```

---

## 📝 Example View Code
```python
from django.http import HttpResponse
from django.conf import settings

def index(request):
    count = settings.REDIS_CLIENT.incr("page_views")
    return HttpResponse(f"This page has been viewed {count} times.")
```

---

## 🎯 Usage
- Open the project in the browser.  
- Refresh the page → counter increases.  
- Check `redis-cli` to see the counter updated in real-time.

---

## 📜 License
This project is for educational purposes. Feel free to modify and use it in your own projects.
