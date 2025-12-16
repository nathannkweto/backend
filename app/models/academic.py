from app.extensions import db

class Department(db.Model):
    __tablename__ = 'departments'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(10), nullable=False) # CS, PHY
    number = db.Column(db.String(5), nullable=False) # 01, 02
    
    lecturers = db.relationship('Lecturer', backref='department', lazy=True)
    courses = db.relationship('Course', backref='department', lazy=True)

class Level(db.Model):
    __tablename__ = 'levels'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False) # Bachelor
    tag = db.Column(db.String(10), nullable=False)  # BSC
    
    programs = db.relationship('Program', backref='level', lazy=True)

class Program(db.Model):
    __tablename__ = 'programs'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    tag = db.Column(db.String(10), nullable=False) # ICT
    number = db.Column(db.String(5), nullable=False) # 01
    
    level_id = db.Column(db.Integer, db.ForeignKey('levels.id'), nullable=False)
    students = db.relationship('Student', backref='program', lazy=True)

class AcademicYear(db.Model):
    __tablename__ = 'academic_years'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20), nullable=False) # 2024/2025
    
    semesters = db.relationship('Semester', backref='academic_year', lazy=True)

class Semester(db.Model):
    __tablename__ = 'semesters'
    id = db.Column(db.Integer, primary_key=True)
    semester_number = db.Column(db.Integer, nullable=False) # 1 or 2
    is_active = db.Column(db.Boolean, default=True)
    
    academic_year_id = db.Column(db.Integer, db.ForeignKey('academic_years.id'), nullable=False)
    results = db.relationship('Result', backref='semester', lazy=True)

class Course(db.Model):
    __tablename__ = 'courses'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(10), nullable=False) # 101, 203
    
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=False)

class GradingScheme(db.Model):
    __tablename__ = 'grading_schemes'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50)) # e.g. "Standard 2025"
    upper_mark = db.Column(db.Float, nullable=False)
    lower_mark = db.Column(db.Float, nullable=False)
    mention = db.Column(db.String(2), nullable=False) # A, B, C

class Result(db.Model):
    __tablename__ = 'results'
    id = db.Column(db.Integer, primary_key=True)
    score = db.Column(db.Float, nullable=False)
    grade = db.Column(db.String(2)) # Auto-calculated
    pass_mark = db.Column(db.Float, default=40.0)
    
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)
    semester_id = db.Column(db.Integer, db.ForeignKey('semesters.id'), nullable=False)