from app.models.academic import Department, Program, Level
from app.models.user import Student, Lecturer, Admin
from app.extensions import db
from datetime import datetime

def generate_student_id(level_id, program_id, enrollment_date):
    """
    Format: lllyyppnnnn (Level Tag + Year + Program Num + Count)
    Example: CRT25020035
    """
    level = Level.query.get(level_id)
    program = Program.query.get(program_id)
    year_suffix = enrollment_date.strftime('%y') # '25'
    
    # Prefix: CRT + 25 + 02
    prefix = f"{level.tag}{year_suffix}{program.number}"
    
    # Get count of students matching this prefix to increment
    # Note: In production, use a more robust locking mechanism (e.g. Redis)
    last_student = Student.query.filter(Student.student_id.like(f"{prefix}%")).order_by(Student.student_id.desc()).first()
    
    if last_student:
        last_number = int(last_student.student_id[len(prefix):])
        new_number = last_number + 1
    else:
        new_number = 1
        
    # Pad with zeros to make 4 digits (nnnn)
    return f"{prefix}{new_number:04d}"

def generate_lecturer_id(department_id, employment_date):
    """
    Format: yydddnnn (Year + Dept Code + Count)
    Example: 24MAT003
    """
    dept = Department.query.get(department_id)
    year_suffix = employment_date.strftime('%y')
    
    prefix = f"{dept.code}{year_suffix}" # e.g. MAT24 (Adjusted order based on common reading, or strict yyddd as requested: 24MAT)
    prefix_strict = f"{year_suffix}{dept.code}"
    
    last_lecturer = Lecturer.query.filter(Lecturer.staff_id.like(f"{prefix_strict}%")).order_by(Lecturer.staff_id.desc()).first()
    
    if last_lecturer:
        last_number = int(last_lecturer.staff_id[len(prefix_strict):])
        new_number = last_number + 1
    else:
        new_number = 1
        
    return f"{prefix_strict}{new_number:03d}"