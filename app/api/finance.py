from flask import Blueprint, request, jsonify
from app.models.finance import Transaction, Fee
from app.extensions import db
from datetime import datetime

finance_bp = Blueprint('finance', __name__, url_prefix='/api/v1/finance')

@finance_bp.route('/transactions', methods=['GET'])
def get_transactions():
    t_type = request.args.get('type') # income, expense
    query = Transaction.query
    
    if t_type:
        query = query.filter_by(type=t_type)
        
    transactions = query.order_by(Transaction.date.desc()).all()
    
    data = [{
        "id": t.id,
        "title": t.title,
        "amount": t.amount,
        "type": t.type,
        "date": t.date.isoformat()
    } for t in transactions]
    
    return jsonify({"success": True, "data": data})

@finance_bp.route('/transactions', methods=['POST'])
def add_transaction():
    data = request.get_json()
    
    new_trans = Transaction(
        title=data['title'],
        type=data['type'],
        amount=data['amount'],
        note=data.get('note'),
        date=datetime.utcnow() # Or parse from input
    )
    
    db.session.add(new_trans)
    db.session.commit()
    
    return jsonify({"success": True, "message": "Transaction recorded"}), 201

@finance_bp.route('/fees/pay', methods=['POST'])
def pay_fee():
    """
    Links a fee payment to a student and records it as Income transaction automatically.
    """
    data = request.get_json()
    student_id = data['student_id']
    amount = data['amount']
    
    try:
        # 1. Record Transaction
        tx = Transaction(
            title=f"Fee Payment - Student {student_id}",
            type="income",
            amount=amount,
            date=datetime.utcnow()
        )
        db.session.add(tx)
        db.session.flush() # Get ID
        
        # 2. Update/Create Fee Record
        # Logic depends if fee is partial or full. 
        # Here we assume it marks a specific fee entry as paid.
        fee_entry = Fee.query.filter_by(student_id=student_id, status='pending').first()
        if fee_entry:
            fee_entry.status = 'paid'
            fee_entry.transaction_id = tx.id
            fee_entry.amount_due = max(0, fee_entry.amount_due - amount)
        
        db.session.commit()
        return jsonify({"success": True, "message": "Fee payment recorded"}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500