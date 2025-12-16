from flask import Blueprint, request, jsonify
from app.models.academic import Result, Course, Semester
from app.models.user import Student
from app.extensions import db

results_bp = Blueprint('results', __name__, url_prefix='/api/v1/results')

@results_bp.route('/batch', methods=['POST'])
def upload_batch_results():
    """
    Receives list of grades for a specific student in a semester
    """
    data = request.get_json()
    student_db_id = data.get('student_db_id')
    semester_id = data.get('semester_id')
    grades = data.get('grades') # List of {course_id, score}

    if not grades:
        return jsonify({"success": False, "message": "No grades provided"}), 400

    try:
        saved_results = []
        for item in grades:
            score = float(item['score'])
            
            # Simple Auto-Grading Logic (Can be moved to a util function)
            grade = 'F'
            if score >= 80: grade = 'A'
            elif score >= 70: grade = 'B'
            elif score >= 60: grade = 'C'
            elif score >= 50: grade = 'D'
            
            # Check if result exists to update, else create
            existing = Result.query.filter_by(
                student_id=student_db_id, 
                course_id=item['course_id'], 
                semester_id=semester_id
            ).first()

            if existing:
                existing.score = score
                existing.grade = grade
            else:
                new_result = Result(
                    student_id=student_db_id,
                    course_id=item['course_id'],
                    semester_id=semester_id,
                    score=score,
                    grade=grade
                )
                db.session.add(new_result)
        
        db.session.commit()
        return jsonify({"success": True, "message": "Results uploaded successfully"}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500

@results_bp.route('/transcript/<int:student_id>', methods=['GET'])
def get_transcript(student_id):
    """
    Generates structured data for the Transcript UI
    """
    student = Student.query.get_or_404(student_id)
    results = Result.query.filter_by(student_id=student_id).all()
    
    # Organize by Semester
    transcript_data = {}
    
    for res in results:
        sem_name = f"Year {res.semester.academic_year.name} - Sem {res.semester.semester_number}"
        
        if sem_name not in transcript_data:
            transcript_data[sem_name] = []
            
        transcript_data[sem_name].append({
            "course": res.course.name,
            "code": res.course.code,
            "score": res.score,
            "grade": res.grade
        })
        
    return jsonify({
        "success": True,
        "student": {
            "name": f"{student.first_name} {student.last_name}",
            "id": student.student_id,
            "program": student.program.name
        },
        "transcript": transcript_data
    })