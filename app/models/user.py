from app.extensions import db
from datetime import datetime

# Base User Model
class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False) # 'admin', 'lecturer', 'student'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Polymorphic setup
    __mapper_args__ = {
        'polymorphic_identity': 'user',
        'polymorphic_on': role
    }

class Admin(User):
    __tablename__ = 'admins'
    
    id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20))
    admin_number = db.Column(db.String(20), unique=True, nullable=False) # e.g. MCE001
    
    __mapper_args__ = {
        'polymorphic_identity': 'admin',
    }

class Lecturer(User):
    __tablename__ = 'lecturers'
    
    id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20))
    staff_id = db.Column(db.String(20), unique=True, nullable=False) # e.g. MAT25001
    employment_date = db.Column(db.Date, nullable=False)
    
    # Foreign Keys
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'))
    
    __mapper_args__ = {
        'polymorphic_identity': 'lecturer',
    }

class Student(User):
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    national_id = db.Column(db.String(50), unique=True)
    phone = db.Column(db.String(20))
    student_id = db.Column(db.String(20), unique=True, nullable=False) # e.g. CRT25020035
    enrollment_date = db.Column(db.Date, nullable=False)
    
    # Foreign Keys
    program_id = db.Column(db.Integer, db.ForeignKey('programs.id'))
    # Note: Study level is usually derived from Program, but if you need it explicitly:
    # level_id = db.Column(db.Integer, db.ForeignKey('levels.id'))

    # Relationships
    results = db.relationship('Result', backref='student', lazy=True)
    fees = db.relationship('Fee', backref='student', lazy=True)
    
    __mapper_args__ = {
        'polymorphic_identity': 'student',
    }