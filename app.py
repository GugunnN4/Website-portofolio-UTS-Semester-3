
import os
import uuid
from datetime import datetime

from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager, UserMixin, login_user, logout_user,
    login_required, current_user,
)
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

app = Flask(__name__)

os.makedirs(app.instance_path, exist_ok=True)

DB_PATH = os.path.join(app.instance_path, "portofolio.db")

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "kunci-dev-ganti-nanti"
)

app.config["UPLOAD_FOLDER"] = os.path.join(app.static_folder, "img")
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "gif"}
STATUS_VALID = ("completed", "progress", "concept")

db = SQLAlchemy(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"
login_manager.login_message = "Silakan login dulu."


class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    judul = db.Column(db.String(100), nullable=False)
    deskripsi = db.Column(db.Text, nullable=False)
    tag = db.Column(db.String(100))
    link = db.Column(db.String(200))
    kategori = db.Column(db.String(50))
    status = db.Column(db.String(20), default="completed")
    gambar = db.Column(db.String(200))
    dibuat = db.Column(db.DateTime, default=datetime.now)

    @property
    def daftar_tag(self):
        if not self.tag:
            return []
        return [t.strip() for t in self.tag.split(",") if t.strip()]


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def cek_password(self, password):
        return check_password_hash(self.password_hash, password)


@login_manager.user_loader
def muat_user(user_id):
    return db.session.get(User, int(user_id))


with app.app_context():
    db.create_all()


def ekstensi_diizinkan(nama_file):
    return (
        "." in nama_file
        and nama_file.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def simpan_gambar(file):
    nama_asli = secure_filename(file.filename)

    if not nama_asli or not ekstensi_diizinkan(nama_asli):
        raise ValueError(
            "Format gambar harus PNG, JPG, JPEG, WEBP, atau GIF."
        )

    ekstensi = nama_asli.rsplit(".", 1)[1].lower()
    nama_baru = f"{uuid.uuid4().hex}.{ekstensi}"

    lokasi = os.path.join(app.config["UPLOAD_FOLDER"], nama_baru)
    file.save(lokasi)

    return nama_baru


def validasi_project(form, gambar_lama=""):
    data = {
        "judul": form.get("judul", "").strip(),
        "deskripsi": form.get("deskripsi", "").strip(),
        "tag": form.get("tag", "").strip(),
        "link": form.get("link", "").strip(),
        "kategori": form.get("kategori", "").strip(),
        "status": form.get("status", "completed"),
        "gambar": gambar_lama,
    }

    errors = []

    if not data["judul"]:
        errors.append("Judul wajib diisi.")
    elif len(data["judul"]) > 100:
        errors.append("Judul maksimal 100 karakter.")

    if not data["deskripsi"]:
        errors.append("Deskripsi wajib diisi.")

    if len(data["tag"]) > 100:
        errors.append("Tag maksimal 100 karakter.")

    if len(data["kategori"]) > 50:
        errors.append("Kategori maksimal 50 karakter.")

    if data["status"] not in STATUS_VALID:
        errors.append("Status tidak valid.")

    if data["link"]:
        if not data["link"].startswith(("http://", "https://")):
            errors.append("Link harus diawali http:// atau https://")
        elif len(data["link"]) > 200:
            errors.append("Link maksimal 200 karakter.")

    return data, errors


@app.route("/")
def home():
    projects = Project.query.order_by(Project.dibuat.desc()).all()
    return render_template("index.html", projects=projects)


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username).first()

        if user and user.cek_password(password):
            login_user(user)
            return redirect(url_for("dashboard"))

        flash("Username atau password salah.", "error")

    return render_template("login.html")


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("Kamu sudah logout.", "info")
    return redirect(url_for("login"))


@app.route("/admin")
@login_required
def dashboard():
    projects = Project.query.order_by(Project.dibuat.desc()).all()
    return render_template("dashboard.html", projects=projects)


@app.route("/admin/project/tambah", methods=["GET", "POST"])
@login_required
def tambah_project():
    data = {
        "judul": "",
        "deskripsi": "",
        "tag": "",
        "link": "",
        "kategori": "",
        "status": "completed",
        "gambar": "",
    }

    if request.method == "POST":
        data, errors = validasi_project(request.form)

        file_gambar = request.files.get("gambar")

        if file_gambar and file_gambar.filename:
            if not ekstensi_diizinkan(file_gambar.filename):
                errors.append(
                    "Format gambar harus PNG, JPG, JPEG, WEBP, atau GIF."
                )

        if errors:
            for pesan in errors:
                flash(pesan, "error")
        else:
            if file_gambar and file_gambar.filename:
                try:
                    data["gambar"] = simpan_gambar(file_gambar)
                except ValueError as e:
                    flash(str(e), "error")
                    return render_template(
                        "project_form.html",
                        judul_halaman="Tambah Project",
                        data=data,
                    )

            project = Project(**data)
            db.session.add(project)
            db.session.commit()

            flash("Project berhasil ditambahkan.", "info")
            return redirect(url_for("dashboard"))

    return render_template(
        "project_form.html",
        judul_halaman="Tambah Project",
        data=data,
    )


@app.route("/admin/project/<int:id>/edit", methods=["GET", "POST"])
@login_required
def edit_project(id):
    project = db.get_or_404(Project, id)

    data = {
        "judul": project.judul,
        "deskripsi": project.deskripsi,
        "tag": project.tag or "",
        "link": project.link or "",
        "kategori": project.kategori or "",
        "status": project.status or "completed",
        "gambar": project.gambar or "",
    }

    if request.method == "POST":
        data, errors = validasi_project(
            request.form,
            project.gambar or ""
        )

        file_gambar = request.files.get("gambar")

        if file_gambar and file_gambar.filename:
            if not ekstensi_diizinkan(file_gambar.filename):
                errors.append(
                    "Format gambar harus PNG, JPG, JPEG, WEBP, atau GIF."
                )

        if errors:
            for pesan in errors:
                flash(pesan, "error")
        else:
            if file_gambar and file_gambar.filename:
                try:
                    data["gambar"] = simpan_gambar(file_gambar)
                except ValueError as e:
                    flash(str(e), "error")
                    return render_template(
                        "project_form.html",
                        judul_halaman="Edit Project",
                        data=data,
                    )

            for kolom, nilai in data.items():
                setattr(project, kolom, nilai)

            db.session.commit()

            flash("Project berhasil diperbarui.", "info")
            return redirect(url_for("dashboard"))

    return render_template(
        "project_form.html",
        judul_halaman="Edit Project",
        data=data,
    )


@app.route("/admin/project/<int:id>/hapus", methods=["POST"])
@login_required
def hapus_project(id):
    project = db.get_or_404(Project, id)

    db.session.delete(project)
    db.session.commit()

    flash("Project berhasil dihapus.", "info")
    return redirect(url_for("dashboard"))


@app.errorhandler(413)
def ukuran_file_terlalu_besar(error):
    flash("Ukuran gambar terlalu besar. Maksimal 5 MB.", "error")
    return redirect(request.referrer or url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=False)