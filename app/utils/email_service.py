import threading

def send_async_email(app, subject, recipient, body):
    """
    Simulates sending an email in a background thread to avoid blocking the API.
    """
    with app.app_context():
        # In Production: using flask_mail.Message logic here
        print(f"\n[EMAIL MOCK] To: {recipient}")
        print(f"Subject: {subject}")
        print(f"Body: {body}\n")

def send_user_credentials(email, name, user_id, password):
    from flask import current_app
    # Run in a separate thread so the user gets an instant API response
    app = current_app._get_current_object()
    msg_body = f"Hello {name},\n\nYour account has been created.\nID: {user_id}\nPassword: {password}\n\nPlease login and change your password."
    
    threading.Thread(target=send_async_email, args=(app, "Welcome to College Portal", email, msg_body)).start()