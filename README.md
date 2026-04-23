# EduNova AI — Flask Backend (wd_project_db)

## Project Structure

```
edunova-backend/
├── app.py              ← Flask entry point
├── config.py           ← DB URI, secret key
├── db.py               ← SQLAlchemy instance
├── models.py           ← Models mapped to wd_project_db tables
├── requirements.txt
├── .env.example
└── routes/
    ├── auth.py         ← /api/auth     — student register/login, instructor login
    ├── courses.py      ← /api/courses  — list, search, enroll, progress, reviews
    ├── dashboard.py    ← /api/dashboard— student stats & enrollments
    ├── payment.py      ← /api/payments — pay for a course (auto-enrolls)
    ├── contact.py      ← /api/contact  — contact form submissions
    └── chat.py         ← /api/chat     — AI chatbot (optional)
```

## Database Tables → Models

| MySQL Table  | SQLAlchemy Model | Notes                          |
|--------------|-----------------|-------------------------------|
| student      | Student         | Auth + profile                |
| instructor   | Instructor      | Auth + bio                    |
| category     | Category        | Course categories             |
| course       | Course          | FK → instructor, category     |
| lesson       | Lesson          | FK → course, ordered          |
| enrollment   | Enrollment      | FK → student, course          |
| review       | Review          | FK → student, course, 1–5 ⭐  |
| payment      | Payment         | FK → student, course          |

## Quick Start

### 1. Create .env
```bash
cp .env.example .env
# Edit .env — set your MySQL password
```

### 2. Install
```bash
pip install -r requirements.txt
```

### 3. Run
```bash
python app.py
```

> ⚠️ The backend **does NOT create or modify tables** — it connects directly to your existing `wd_project_db`.

---

## API Reference

### Auth `/api/auth`
| Method | Path                  | Body                                               |
|--------|-----------------------|----------------------------------------------------|
| POST   | `/register`           | `{first_name, last_name, email, password, phone_no, date_of_birth}` |
| POST   | `/login`              | `{email, password}`                                |
| POST   | `/instructor/login`   | `{email, password}`                                |
| POST   | `/logout`             | —                                                  |
| GET    | `/me`                 | —                                                  |

### Courses `/api/courses`
| Method | Path                        | Params / Body                        |
|--------|-----------------------------|--------------------------------------|
| GET    | `/`                         | `?category_id=1&level=Beginner&q=py` |
| GET    | `/categories`               | —                                    |
| GET    | `/<id>`                     | — (includes lessons)                 |
| GET    | `/<id>/reviews`             | —                                    |
| POST   | `/<id>/reviews`             | `{rating, comment}`                  |
| POST   | `/<id>/enroll`              | — (auth required)                    |
| PATCH  | `/<id>/progress`            | `{completion_percentage: 0–100}`     |

### Payments `/api/payments`
| Method | Path | Body                              |
|--------|------|-----------------------------------|
| POST   | `/`  | `{course_id, payment_method}`     |
| GET    | `/`  | —                                 |

### Dashboard `/api/dashboard`
| Method | Path       | Body                                      |
|--------|------------|-------------------------------------------|
| GET    | `/`        | —                                         |
| PATCH  | `/profile` | `{first_name, last_name, phone_no}`       |

### Contact `/api/contact`
| Method | Path | Body                            |
|--------|------|---------------------------------|
| POST   | `/`  | `{full_name, email, message}`   |
