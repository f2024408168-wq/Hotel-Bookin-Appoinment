# Hotel Booking Project

A hotel booking web application built with FastAPI, Jinja2 templates, and MongoDB.

## Project Structure

```
hotel-booking-project/
├── main.py
├── database.py
├── models.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── sql/
│   └── create_table.sql
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000 in your browser.
