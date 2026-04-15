# TezCV.uz Backend

Django REST API backend for storing CV data and generating downloadable PDF resumes.

## Stack

- Python
- Django
- Django REST Framework
- SQLite by default, PostgreSQL via environment variables
- ReportLab for PDF generation

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Environment

Copy `.env.example` into your preferred environment management solution and set values for production.

## API

- `POST /api/cv/` creates a CV and returns its ID
- `GET /api/cv/<id>/` returns CV data
- `POST /api/cv/<id>/pdf/` generates and downloads the CV PDF

## Example Payload

```json
{
  "first_name": "Ali",
  "last_name": "Karimov",
  "email": "ali@example.com",
  "phone": "+998901234567",
  "about": "Backend developer with experience building scalable APIs.",
  "experience": [
    {
      "position": "Backend Developer",
      "company": "TezCV",
      "start_date": "2024-01",
      "end_date": "Present",
      "description": "Built Django REST APIs for CV generation."
    }
  ],
  "education": [
    {
      "degree": "BSc Computer Science",
      "institution": "TUIT",
      "year": "2023"
    }
  ],
  "skills": ["Python", "Django", "REST API", "PostgreSQL"]
}
```
