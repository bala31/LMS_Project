# Institution LMS — React + FastAPI + MySQL

A local-development MVP with Student and Admin portals.

## Requirements
- Python 3.11+
- Node.js 20+
- MySQL 8+

## 1. Create the database
Open MySQL Workbench or the MySQL CLI and run `database/schema.sql`.

## 2. Backend setup
```bash
cd backend
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```
Copy `.env.example` to `.env` and update the MySQL username/password and secret key.
```bash
uvicorn app.main:app --reload
```
API docs: http://127.0.0.1:8000/docs

On first startup, the app creates tables and seeds a demo admin and sample domains/courses/batches.
Demo admin: `admin@institution.local` / `Admin@12345`
Change this password immediately and do not use demo credentials in production.

## 3. Frontend setup
In another terminal:
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173

## 4. First use
1. Sign in as the demo admin.
2. Review domains, courses and batches in the admin dashboard.
3. Register a student using the Register link.
4. Sign in as the student, browse classes and enroll.
5. As admin, approve or reject enrollments.

## Important production hardening
This is a starter MVP, not a fully audited production deployment. Before public launch:
- Replace the demo admin password and `SECRET_KEY`.
- Use HTTPS and secure, HttpOnly cookies or a carefully configured token strategy.
- Add email verification, password reset, rate limiting, audit logs and backups.
- Configure strict CORS origins and managed secrets.
- Use Alembic migrations instead of `create_all`.
- Add automated tests and monitoring.
- Do not expose database credentials or `.env` in source control.
