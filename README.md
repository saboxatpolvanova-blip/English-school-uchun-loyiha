# ENGLISH PRO — Django Full-Stack Center Management

Professional starting platform for English learning center administration. Includes Django + DRF API, PostgreSQL configuration, JWT authentication, role field, student/teacher/group/attendance/payment/homework data models, dashboard endpoint, Swagger, responsive dashboard template, Docker setup and starter tests.

> This is a functional project foundation, not a certified production deployment. Before real center use, complete role-by-role object-level API permissions, student self-service filtering, homework submission/grading actions, notification delivery, financial exports/receipts, analytics charts, and deployment hardening. No online payment or Telegram message is claimed to be active without provider credentials.

## Local setup
1. Install Python 3.12+ and PostgreSQL.
2. Create database `english_pro`.
3. Copy `.env.example` to `.env`, set credentials and a secure `SECRET_KEY`.
4. `python -m venv .venv`
5. Windows: `.venv\\Scripts\\activate` | macOS/Linux: `source .venv/bin/activate`
6. `pip install -r requirements.txt`
7. `python manage.py makemigrations`
8. `python manage.py migrate`
9. `python manage.py createsuperuser`
10. `python manage.py runserver`
11. Visit `http://127.0.0.1:8000/`, `/admin/`, `/api/docs/`.

## Docker
Copy `.env.example` to `.env`, then run `docker compose up --build`. Database starts in its named volume. Apply migrations and create an admin user with `docker compose exec web python manage.py createsuperuser`.

## API
- `POST /api/auth/login/` — JWT token pair
- `POST /api/auth/token/refresh/` — refresh token
- `GET /api/auth/me/` — authenticated account details
- `/api/students/`, `/api/teachers/`, `/api/groups/`, `/api/attendance/`, `/api/payments/`, `/api/homework/` — DRF CRUD endpoints
- `GET /api/dashboard/stats/` — database-backed summary
- `/api/schema/` and `/api/docs/` — OpenAPI / Swagger UI

## Security notes
Set `DEBUG=False`, a strong secret key and production `ALLOWED_HOSTS`; configure HTTPS, secure cookies, backups, logging, and least-privilege database access. Do not expose student data publicly. Verify and extend permissions before deployment.
