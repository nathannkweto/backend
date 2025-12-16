# app/utils/email_service.py
from flask_mail import Message
from app.extensions import mail
from flask import current_app
import threading

def _send_async_email(app, msg):
    """Internal function to send email within the app context"""
    with app.app_context():
        try:
            mail.send(msg)
            print(f"Email sent to {msg.recipients}")
        except Exception as e:
            print(f"Failed to send email: {e}")

def send_user_credentials(email, name, user_id, password):
    """
    Constructs the message and starts the background thread.
    """
    subject = "Welcome to College Portal - Account Details"
    
    body = f"""
    Dear {name},

    Welcome to the College Portal. Your account has been successfully created.

    Here are your login credentials:
    --------------------------------
    User ID:  {user_id}
    Password: {password}
    --------------------------------

    Please login immediately and change your password.

    Regards,
    IT Administration
    """

    # Get the current app object to pass to the thread
    app = current_app._get_current_object()
    
    msg = Message(subject=subject, recipients=[email], body=body)
    
    # Send in background thread
    thr = threading.Thread(target=_send_async_email, args=(app, msg))
    thr.start()