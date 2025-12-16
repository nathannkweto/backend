from flask import Blueprint, request, jsonify
from app.models.academic import Department, Level, Program, Course, Semester, AcademicYear
from app.extensions import db

curriculum_bp = Blueprint('curriculum', __name__, url_prefix='/api/v1/curriculum')

# --- Departments ---
@curriculum_bp.route('/departments', methods=['GET', 'POST'])
def manage_departments():
    if request.method == 'POST':
        data = request.get_json()
        dept = Department(name=data['name'], code=data['code'], number=data['number'])
        db.session.add(dept)
        db.session.commit()
        return jsonify({"success": True, "message": "Department created"}), 201
    
    depts = Department.query.all()
    return jsonify({"success": True, "data": [{"id": d.id, "name": d.name, "code": d.code} for d in depts]})

# --- Semesters (The Float Button Logic) ---
@curriculum_bp.route('/semesters/current', methods=['GET'])
def get_current_semester():
    # Logic: Get the semester with the highest ID or flagged as active
    sem = Semester.query.filter_by(is_active=True).first()
    if not sem:
        return jsonify({"success": False, "message": "No active semester"}), 404
    
    return jsonify({
        "success": True,
        "data": {
            "id": sem.id,
            "number": sem.semester_number,
            "academic_year": sem.academic_year.name
        }
    })

@curriculum_bp.route('/semesters', methods=['POST'])
def open_semester():
    data = request.get_json()
    
    # 1. Close previous semesters
    Semester.query.update({Semester.is_active: False})
    
    # 2. Create new one
    new_sem = Semester(
        semester_number=data['semester_number'],
        academic_year_id=data['academic_year_id'],
        is_active=True
    )
    db.session.add(new_sem)
    db.session.commit()
    return jsonify({"success": True, "message": "New semester started"}), 201

# --- Academics: Levels -> Programs -> Courses ---
@curriculum_bp.route('/levels', methods=['GET'])
def get_levels():
    levels = Level.query.all()
    # Nested response for the UI tree
    data = []
    for l in levels:
        programs = [{"id": p.id, "name": p.name, "code": p.tag} for p in l.programs]
        data.append({
            "id": l.id,
            "name": l.name,
            "programs": programs
        })
    return jsonify({"success": True, "data": data})

@curriculum_bp.route('/programs', methods=['POST'])
def add_program():
    data = request.get_json()
    prog = Program(
        name=data['name'], 
        tag=data['tag'], 
        number=data['program_number'], 
        level_id=data['level_id']
    )
    db.session.add(prog)
    db.session.commit()
    return jsonify({"success": True, "message": "Program added"}), 201

@curriculum_bp.route('/courses', methods=['POST'])
def add_course():
    data = request.get_json()
    course = Course(
        name=data['name'],
        code=data['code'],
        department_id=data['department_id']
        # Note: Linking course to Program usually happens via a junction table or logic
        # For this schema, courses belong to Depts, and Programs pick from Depts.
    )
    db.session.add(course)
    db.session.commit()
    return jsonify({"success": True, "message": "Course added"}), 201