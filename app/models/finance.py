from app.extensions import db
from datetime import datetime

class Transaction(db.Model):
    __tablename__ = 'transactions'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    type = db.Column(db.String(10), nullable=False) # 'income', 'expense'
    amount = db.Column(db.Float, nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    note = db.Column(db.Text)
    
    # If a transaction is a fee payment, it links here
    fees = db.relationship('Fee', backref='transaction', lazy=True)

class Fee(db.Model):
    __tablename__ = 'fees'
    id = db.Column(db.Integer, primary_key=True)
    status = db.Column(db.String(20), default='pending') # 'pending', 'paid'
    amount_due = db.Column(db.Float, nullable=False)
    
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    transaction_id = db.Column(db.Integer, db.ForeignKey('transactions.id'), nullable=True)