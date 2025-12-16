from flask import Blueprint, jsonify
from app.models.user import Student, Lecturer
from app.models.academic import Program, Level
from app.models.finance import Transaction
from sqlalchemy import func

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/api/v1/dashboard')

@dashboard_bp.route('/metrics', methods=['GET'])
def get_metrics():
    return jsonify({
        "success": True,
        "data": {
            "students": Student.query.count(),
            "lecturers": Lecturer.query.count(),
            "levels": Level.query.count(),
            "programs": Program.query.count()
        }
    })

@dashboard_bp.route('/finance', methods=['GET'])
def get_finance_health():
    # Simple aggregation
    income = db.session.query(func.sum(Transaction.amount)).filter_by(type='income').scalar() or 0
    expense = db.session.query(func.sum(Transaction.amount)).filter_by(type='expense').scalar() or 0
    
    return jsonify({
        "success": True,
        "data": {
            "income": income,
            "expenses": expense,
            "net_balance": income - expense
        }
    })