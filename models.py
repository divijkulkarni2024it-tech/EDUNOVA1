from db import db
from datetime import datetime, date
from werkzeug.security import generate_password_hash, check_password_hash


class Student(db.Model):
    __tablename__ = "student"

    student_id         = db.Column(db.Integer,     primary_key=True)
    first_name         = db.Column(db.String(100))
    last_name          = db.Column(db.String(100))
    email              = db.Column(db.String(120),  unique=True)
    password           = db.Column(db.String(256))
    phone_no           = db.Column(db.String(20))
    date_of_birth      = db.Column(db.Date)
    registration_date  = db.Column(db.DateTime,     default=datetime.utcnow)

    enrollments = db.relationship("Enrollment", backref="student", lazy=True)
    reviews     = db.relationship("Review",     backref="student", lazy=True)
    payments    = db.relationship("Payment",    backref="student", lazy=True)

    def set_password(self, raw: str):
        self.password = generate_password_hash(raw)

    def check_password(self, raw: str) -> bool:
        return check_password_hash(self.password, raw)

    def to_dict(self):
        return {
            "student_id":        self.student_id,
            "first_name":        self.first_name,
            "last_name":         self.last_name,
            "full_name":         f"{self.first_name} {self.last_name}",
            "email":             self.email,
            "phone_no":          self.phone_no,
            "date_of_birth":     self.date_of_birth.isoformat()    if self.date_of_birth    else None,
            "registration_date": self.registration_date.isoformat() if self.registration_date else None,
        }


class Instructor(db.Model):
    __tablename__ = "instructor"

    instructor_id  = db.Column(db.Integer,  primary_key=True)
    first_name     = db.Column(db.String(100))
    last_name      = db.Column(db.String(100))
    email          = db.Column(db.String(120), unique=True)
    password       = db.Column(db.String(256))
    bio            = db.Column(db.Text)
    experience_yrs = db.Column(db.Integer)
    join_date      = db.Column(db.Date)

    courses = db.relationship("Course", backref="instructor", lazy=True)

    def set_password(self, raw: str):
        self.password = generate_password_hash(raw)

    def check_password(self, raw: str) -> bool:
        return check_password_hash(self.password, raw)

    def to_dict(self):
        return {
            "instructor_id":  self.instructor_id,
            "first_name":     self.first_name,
            "last_name":      self.last_name,
            "full_name":      f"{self.first_name} {self.last_name}",
            "email":          self.email,
            "bio":            self.bio,
            "experience_yrs": self.experience_yrs,
            "join_date":      self.join_date.isoformat() if self.join_date else None,
        }


class Category(db.Model):
    __tablename__ = "category"

    category_id   = db.Column(db.Integer,    primary_key=True)
    category_name = db.Column(db.String(100))
    description   = db.Column(db.Text)

    courses = db.relationship("Course", backref="category", lazy=True)

    def to_dict(self):
        return {
            "category_id":   self.category_id,
            "category_name": self.category_name,
            "description":   self.description,
        }


class Course(db.Model):
    __tablename__ = "course"

    course_id     = db.Column(db.Integer,      primary_key=True)
    instructor_id = db.Column(db.Integer,      db.ForeignKey("instructor.instructor_id"))
    title         = db.Column(db.String(200))
    description   = db.Column(db.Text)
    category_id   = db.Column(db.Integer,      db.ForeignKey("category.category_id"))
    price         = db.Column(db.Numeric(10,2))
    level         = db.Column(db.String(50))
    duration      = db.Column(db.Integer)
    created_at    = db.Column(db.DateTime,     default=datetime.utcnow)

    enrollments = db.relationship("Enrollment", backref="course", lazy=True)
    reviews     = db.relationship("Review",     backref="course", lazy=True)
    payments    = db.relationship("Payment",    backref="course", lazy=True)
    lessons     = db.relationship("Lesson",     backref="course", lazy=True, order_by="Lesson.order_number")

    def avg_rating(self):
        if not self.reviews:
            return None
        return round(sum(r.rating for r in self.reviews) / len(self.reviews), 1)

    def to_dict(self, include_lessons=False):
        d = {
            "course_id":     self.course_id,
            "title":         self.title,
            "description":   self.description,
            "price":         float(self.price) if self.price is not None else None,
            "level":         self.level,
            "duration":      self.duration,
            "created_at":    self.created_at.isoformat() if self.created_at else None,
            "category":      self.category.to_dict() if self.category else None,
            "instructor":    self.instructor.to_dict() if self.instructor else None,
            "avg_rating":    self.avg_rating(),
            "total_reviews": len(self.reviews),
            "enrolled":      len(self.enrollments),
        }
        if include_lessons:
            d["lessons"] = [l.to_dict() for l in self.lessons]
        return d


class Lesson(db.Model):
    __tablename__ = "lesson"

    lesson_id    = db.Column(db.Integer,    primary_key=True)
    course_id    = db.Column(db.Integer,    db.ForeignKey("course.course_id"))
    title        = db.Column(db.String(200))
    content_type = db.Column(db.String(50))
    video_url    = db.Column(db.String(500))
    duration     = db.Column(db.Integer)
    order_number = db.Column(db.Integer)

    def to_dict(self):
        return {
            "lesson_id":    self.lesson_id,
            "course_id":    self.course_id,
            "title":        self.title,
            "content_type": self.content_type,
            "video_url":    self.video_url,
            "duration":     self.duration,
            "order_number": self.order_number,
        }


class Enrollment(db.Model):
    __tablename__ = "enrollment"

    enrollment_id         = db.Column(db.Integer,    primary_key=True)
    student_id            = db.Column(db.Integer,    db.ForeignKey("student.student_id"))
    course_id             = db.Column(db.Integer,    db.ForeignKey("course.course_id"))
    enrollment_date       = db.Column(db.DateTime,   default=datetime.utcnow)
    status                = db.Column(db.String(50), default="active")
    completion_percentage = db.Column(db.Integer,    default=0)

    def to_dict(self):
        return {
            "enrollment_id":         self.enrollment_id,
            "student_id":            self.student_id,
            "course":                self.course.to_dict() if self.course else None,
            "enrollment_date":       self.enrollment_date.isoformat() if self.enrollment_date else None,
            "status":                self.status,
            "completion_percentage": self.completion_percentage,
        }


class Review(db.Model):
    __tablename__ = "review"

    review_id   = db.Column(db.Integer, primary_key=True)
    student_id  = db.Column(db.Integer, db.ForeignKey("student.student_id"))
    course_id   = db.Column(db.Integer, db.ForeignKey("course.course_id"))
    rating      = db.Column(db.Integer)
    comment     = db.Column(db.Text)
    review_date = db.Column(db.Date,    default=date.today)

    def to_dict(self):
        return {
            "review_id":   self.review_id,
            "student":     self.student.to_dict() if self.student else None,
            "course_id":   self.course_id,
            "rating":      self.rating,
            "comment":     self.comment,
            "review_date": self.review_date.isoformat() if self.review_date else None,
        }


class Payment(db.Model):
    __tablename__ = "payment"

    payment_id     = db.Column(db.Integer,      primary_key=True)
    student_id     = db.Column(db.Integer,      db.ForeignKey("student.student_id"))
    course_id      = db.Column(db.Integer,      db.ForeignKey("course.course_id"))
    amount         = db.Column(db.Numeric(10,2))
    payment_date   = db.Column(db.DateTime,     default=datetime.utcnow)
    payment_method = db.Column(db.String(50))
    payment_status = db.Column(db.String(50),   default="pending")

    def to_dict(self):
        return {
            "payment_id":     self.payment_id,
            "student_id":     self.student_id,
            "course_id":      self.course_id,
            "amount":         float(self.amount) if self.amount is not None else None,
            "payment_date":   self.payment_date.isoformat() if self.payment_date else None,
            "payment_method": self.payment_method,
            "payment_status": self.payment_status,
        }
