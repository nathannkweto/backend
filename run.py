from app import create_app, db
from app.models.user import Admin
from werkzeug.security import generate_password_hash
import sys

app = create_app()

def create_super_admin():
    """Helper to create the first admin user"""
    with app.app_context():
        # Check if admin exists
        if Admin.query.first():
            print("Admin already exists.")
            return

        print("--- Creating Super Admin ---")
        email = input("Enter Email: ")
        password = input("Enter Password: ")
        first = input("First Name: ")
        last = input("Last Name: ")
        
        hashed = generate_password_hash(password)
        
        # MCE001 pattern logic or manual input
        admin = Admin(
            email=email,
            password_hash=hashed,
            role='admin',
            first_name=first,
            last_name=last,
            admin_number="MCE001" # Or autogenerate
        )
        
        db.session.add(admin)
        db.session.commit()
        print(f"Admin {email} created successfully!")

if __name__ == '__main__':
    # Simple CLI argument handling
    if len(sys.argv) > 1 and sys.argv[1] == 'create_admin':
        create_super_admin()
    else:
        app.run(host='0.0.0.0', port=5000, debug=True)