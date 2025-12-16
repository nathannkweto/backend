from flask import Blueprint, request, jsonify
from app.models.user import Student, Lecturer
from app.utils.id_generator import generate_student_id, generate_lecturer_id
from app.extensions import db
from werkzeug.security import generate_password_hash
from datetime import datetime

people_bp = Blueprint('people', __name__, url_prefix='/api/v1')

# --- STUDENTS ---

@people_bp.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()
    
    try:
        # 1. Generate ID
        enrollment_date = datetime.strptime(data['enrollment_date'], '%Y-%m-%d')
        generated_id = generate_student_id(
            level_id=data['study_level_id'], 
            program_id=data['program_id'], 
            enrollment_date=enrollment_date
        )

        # 2. Create Student (User + Student Profile)
        # Password defaults to the generated ID
        hashed_pw = generate_password_hash(generated_id) 
        
        new_student = Student(
            email=data['email'],
            password_hash=hashed_pw,
            role='student',
            first_name=data['first_name'],
            last_name=data['last_name'],
            national_id=data['national_id'],
            phone=data['phone'],
            student_id=generated_id,
            enrollment_date=enrollment_date,
            program_id=data['program_id']
        )

        db.session.add(new_student)
        db.session.commit()
        
        # TODO: Trigger Email Service Here (send generated_id and password)

        return jsonify({
            "success": True, 
            "message": "Student created successfully",
            "data": {"student_id": generated_id, "email": new_student.email}
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500

@people_bp.route('/students', methods=['GET'])
def get_students():
    # Pagination
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('limit', 20, type=int)
    
    students = Student.query.paginate(page=page, per_page=per_page)
    
    output = []
    for s in students.items:
        output.append({
            "db_id": s.id,
            "name": f"{s.first_name} {s.last_name}",
            "student_id": s.student_id,
            "program": s.program.name if s.program else "N/A"
        })
        
    return jsonify({
        "success": True,
        "data": output,
        "meta": {"total": students.total, "pages": students.pages}
    }), 200

# --- LECTURERS ---

@people_bp.route('/lecturers', methods=['POST'])
def add_lecturer():
    data = request.get_json()
    
    try:
        emp_date = datetime.strptime(data['employment_date'], '%Y-%m-%d')
        
        # 1. Generate ID (yydddnnn)
        staff_id = generate_lecturer_id(data['department_id'], emp_date)
        
        # 2. Create Lecturer
        hashed_pw = generate_password_hash(staff_id)
        
        new_lecturer = Lecturer(
            email=data['email'],
            password_hash=hashed_pw,
            role='lecturer',
            first_name=data['first_name'],
            last_name=data['last_name'],
            phone=data['phone'],
            staff_id=staff_id,
            employment_date=emp_date,
            department_id=data['department_id']
        )
        
        db.session.add(new_lecturer)
        db.session.commit()
        
        return jsonify({
            "success": True, 
            "message": "Lecturer registered",
            "data": {"staff_id": staff_id}
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500