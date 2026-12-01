from getpass import getpass

from app import app, db, User

with app.app_context():
    username = input("Username admin: ").strip()
    password = getpass("Password: ")

    if not username or not password:
        print("Username dan password tidak boleh kosong.")
    else:
        user = User.query.filter_by(username=username).first()
        if user is None:
            user = User(username=username)
            db.session.add(user)
            print("Admin baru dibuat.")
        else:
            print("Username sudah ada, password diperbarui.")

        user.set_password(password)
        db.session.commit()