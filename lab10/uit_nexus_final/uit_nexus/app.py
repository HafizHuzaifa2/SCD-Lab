import os
import sqlite3
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, flash, session, g, abort
from werkzeug.security import generate_password_hash, check_password_hash

KARACHI_TZ = ZoneInfo("Asia/Karachi")
DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

def karachi_now():
    """Return the current aware datetime in Pakistan Standard Time."""
    return datetime.now(KARACHI_TZ)


def next_class_for_schedule(sessions, now=None):
    """Find the next upcoming occurrence of any weekly timetable session."""
    now = now or karachi_now()
    options = []
    for item in sessions:
        day_name = item["day_name"]
        if day_name not in DAY_NAMES:
            continue
        day_delta = (DAY_NAMES.index(day_name) - now.weekday()) % 7
        class_date = now.date() + timedelta(days=day_delta)
        try:
            start = datetime.combine(class_date, datetime.strptime(item["start_time"], "%H:%M").time(), tzinfo=KARACHI_TZ)
            end = datetime.combine(class_date, datetime.strptime(item["end_time"], "%H:%M").time(), tzinfo=KARACHI_TZ)
        except ValueError:
            continue
        if end <= now:
            class_date += timedelta(days=7)
            start = datetime.combine(class_date, datetime.strptime(item["start_time"], "%H:%M").time(), tzinfo=KARACHI_TZ)
        if start > now:
            options.append((start, item))
    if not options:
        return None
    start, item = min(options, key=lambda entry: entry[0])
    result = dict(item)
    result["starts_at"] = start
    result["class_date"] = start.date()
    result["date_label"] = start.strftime("%a, %d %b %Y")
    result["time_label"] = start.strftime("%I:%M %p").lstrip("0")
    seconds_left = max(0, int((start - now).total_seconds()))
    minutes_left = seconds_left // 60
    if minutes_left < 1:
        result["starts_in_label"] = "starting now"
    elif minutes_left < 60:
        result["starts_in_label"] = f"in {minutes_left} min"
    elif start.date() == now.date():
        result["starts_in_label"] = f"in {minutes_left // 60}h {minutes_left % 60}m"
    elif start.date() == now.date() + timedelta(days=1):
        result["starts_in_label"] = "tomorrow"
    else:
        result["starts_in_label"] = f"in {(start.date() - now.date()).days} days"
    return result


BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "instance", "portal.db")
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("UIT_NEXUS_SECRET", "dev-only-change-this-secret-key")
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = os.environ.get("HTTPS_ONLY", "0") == "1"


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE COLLATE NOCASE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('student','teacher','admin')),
    active INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
    student_no TEXT NOT NULL UNIQUE,
    program TEXT NOT NULL,
    semester INTEGER NOT NULL DEFAULT 1,
    cgpa REAL NOT NULL DEFAULT 0.0
);
CREATE TABLE IF NOT EXISTS teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
    department TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    credits INTEGER NOT NULL DEFAULT 3,
    teacher_id INTEGER REFERENCES teachers(id),
    capacity INTEGER NOT NULL DEFAULT 40,
    active INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS enrollments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    course_id INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    status TEXT NOT NULL DEFAULT 'enrolled' CHECK(status IN ('enrolled','dropped','completed','repeat')),
    UNIQUE(student_id, course_id)
);
CREATE TABLE IF NOT EXISTS class_sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    day_name TEXT NOT NULL,
    start_time TEXT NOT NULL,
    end_time TEXT NOT NULL,
    room TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id INTEGER NOT NULL REFERENCES class_sessions(id) ON DELETE CASCADE,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    class_date TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('present','absent','late','needs_review')),
    reviewed_by INTEGER REFERENCES users(id),
    UNIQUE(session_id, student_id, class_date)
);
CREATE TABLE IF NOT EXISTS assessments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    title TEXT NOT NULL,
    category TEXT NOT NULL CHECK(category IN ('quiz','assignment','midterm','final')),
    max_marks REAL NOT NULL DEFAULT 100,
    weight REAL NOT NULL DEFAULT 0,
    source TEXT NOT NULL DEFAULT 'manual'
);
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    assessment_id INTEGER NOT NULL REFERENCES assessments(id) ON DELETE CASCADE,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    marks_obtained REAL NOT NULL DEFAULT 0,
    UNIQUE(assessment_id, student_id)
);
CREATE TABLE IF NOT EXISTS fee_vouchers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    voucher_no TEXT NOT NULL UNIQUE,
    total_amount REAL NOT NULL,
    paid_amount REAL NOT NULL DEFAULT 0,
    due_date TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'unpaid'
);
CREATE TABLE IF NOT EXISTS installments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    voucher_id INTEGER NOT NULL REFERENCES fee_vouchers(id) ON DELETE CASCADE,
    installment_no INTEGER NOT NULL,
    amount REAL NOT NULL,
    due_date TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'upcoming'
);
CREATE TABLE IF NOT EXISTS announcements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    audience TEXT NOT NULL DEFAULT 'all',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS support_tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    subject TEXT NOT NULL,
    message TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'open',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS academic_policies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    policy_key TEXT NOT NULL UNIQUE,
    policy_value TEXT NOT NULL,
    description TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS audit_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER REFERENCES users(id),
    action TEXT NOT NULL,
    detail TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""


def init_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript(SCHEMA)
    count = db.execute("SELECT COUNT(*) AS n FROM users").fetchone()["n"]
    if count == 0:
        seed_demo_data(db)
    db.commit()
    db.close()


def seed_demo_data(db):
    users = [
        ("Bilal Khan", "student@uitnexus.demo", "Student@123", "student"),
        ("Ahmed Raza", "teacher@uitnexus.demo", "Teacher@123", "teacher"),
        ("Nexus Admin", "admin@uitnexus.demo", "Admin@123", "admin"),
        ("Hamza Ali", "hamza@uitnexus.demo", "Student@123", "student"),
        ("Ahmad Ahmed", "ahmad@uitnexus.demo", "Student@123", "student"),
    ]
    ids = {}
    for name, email, password, role in users:
        cur = db.execute(
            "INSERT INTO users(full_name,email,password_hash,role) VALUES(?,?,?,?)",
            (name, email, generate_password_hash(password), role),
        )
        ids[email] = cur.lastrowid

    student_specs = [
        (ids["student@uitnexus.demo"], "UIT-26-001", "BS Software Engineering", 6, 2.74),
        (ids["hamza@uitnexus.demo"], "UIT-26-002", "BS Software Engineering", 6, 1.86),
        (ids["ahmad@uitnexus.demo"], "UIT-26-003", "BS Computer Science", 4, 3.42),
    ]
    for spec in student_specs:
        db.execute("INSERT INTO students(user_id,student_no,program,semester,cgpa) VALUES(?,?,?,?,?)", spec)
    db.execute("INSERT INTO teachers(user_id,department) VALUES(?,?)", (ids["teacher@uitnexus.demo"], "Computer Science"))

    teacher_id = db.execute("SELECT id FROM teachers WHERE user_id=?", (ids["teacher@uitnexus.demo"],)).fetchone()["id"]
    courses = [
        ("SE301", "Software Construction", 3, teacher_id, 40),
        ("SE302", "Software Design & Architecture", 3, teacher_id, 40),
        ("CS305", "Database Systems", 3, teacher_id, 35),
        ("CS310", "Artificial Intelligence", 3, teacher_id, 35),
        ("SE201", "Computer Networks", 3, teacher_id, 40),
    ]
    for c in courses:
        db.execute("INSERT INTO courses(code,title,credits,teacher_id,capacity) VALUES(?,?,?,?,?)", c)

    student_rows = db.execute("SELECT id, student_no FROM students ORDER BY id").fetchall()
    course_rows = db.execute("SELECT id, code FROM courses ORDER BY id").fetchall()
    for student in student_rows:
        for course in course_rows[:3]:
            status = "repeat" if student["student_no"] == "UIT-26-002" and course["code"] == "SE301" else "enrolled"
            db.execute("INSERT INTO enrollments(student_id,course_id,status) VALUES(?,?,?)", (student["id"], course["id"], status))

    schedule = [
        (course_rows[0]["id"], "Monday", "09:00", "10:30", "Lab 2"),
        (course_rows[1]["id"], "Monday", "11:00", "12:30", "Room 204"),
        (course_rows[2]["id"], "Tuesday", "10:00", "11:30", "Room 106"),
        (course_rows[3]["id"], "Wednesday", "12:00", "13:30", "Lab 1"),
        (course_rows[4]["id"], "Thursday", "09:00", "10:30", "Room 301"),
    ]
    for s in schedule:
        db.execute("INSERT INTO class_sessions(course_id,day_name,start_time,end_time,room) VALUES(?,?,?,?,?)", s)

    for course in course_rows[:3]:
        for title, category, weight in [
            ("Quiz 1", "quiz", 10), ("Assignment 1", "assignment", 15),
            ("Midterm", "midterm", 25), ("Final Exam", "final", 50)
        ]:
            db.execute("INSERT INTO assessments(course_id,title,category,max_marks,weight,source) VALUES(?,?,?,?,?,?)",
                       (course["id"], title, category, 100, weight, "manual"))

    assessment_rows = db.execute("SELECT id FROM assessments").fetchall()
    for assessment in assessment_rows:
        for student in student_rows:
            score = 76.0 if student["student_no"] == "UIT-26-001" else (54.0 if student["student_no"] == "UIT-26-002" else 88.0)
            db.execute("INSERT INTO marks(assessment_id,student_id,marks_obtained) VALUES(?,?,?)", (assessment["id"], student["id"], score))

    for student in student_rows:
        db.execute("INSERT INTO fee_vouchers(student_id,voucher_no,total_amount,paid_amount,due_date,status) VALUES(?,?,?,?,?,?)",
                   (student["id"], "VN-" + student["student_no"].replace("-", ""), 85000, 25000, "2026-11-15", "partial"))
    announcements = [
        ("Mid-semester academic reminder", "Review your course progress and contact your advisor if you need academic support.", "all"),
        ("Timetable update", "Check your weekly timetable before attending classes. Sample data is for demo purposes.", "all"),
        ("Assessment marks", "Teachers can enter or simulate quiz and assignment marks in the demo portal.", "student"),
    ]
    for a in announcements:
        db.execute("INSERT INTO announcements(title,body,audience) VALUES(?,?,?)", a)
    policies = [
        ("cgpa_warning_threshold", "2.0", "CGPA below this threshold displays an academic warning."),
        ("attendance_target", "75", "Suggested attendance target percentage."),
        ("installment_options", "2,3", "Available demo installment counts."),
        ("course_drop_deadline_days", "7", "Sample course drop deadline policy."),
        ("quiz_weight", "10", "Default sample quiz weight."),
        ("assignment_weight", "15", "Default sample assignment weight."),
        ("midterm_weight", "25", "Default sample midterm weight."),
        ("final_weight", "50", "Default sample final exam weight."),
    ]
    for p in policies:
        db.execute("INSERT INTO academic_policies(policy_key,policy_value,description) VALUES(?,?,?)", p)


def current_user():
    if not session.get("user_id"):
        return None
    return get_db().execute("SELECT id,full_name,email,role FROM users WHERE id=? AND active=1", (session["user_id"],)).fetchone()


@app.context_processor
def inject_globals():
    now = karachi_now()
    return {"current_user": current_user(), "year": now.year, "portal_now": now, "portal_now_iso": now.isoformat()}


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not current_user():
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


def role_required(*roles):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            user = current_user()
            if not user:
                return redirect(url_for("login"))
            if user["role"] not in roles:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


def audit(action, detail):
    user = current_user()
    get_db().execute("INSERT INTO audit_logs(user_id,action,detail) VALUES(?,?,?)",
                     (user["id"] if user else None, action, detail))
    get_db().commit()


@app.route("/")
def index():
    if current_user():
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = get_db().execute("SELECT * FROM users WHERE email=? AND active=1", (email,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            audit("login", "Successful sign-in")
            return redirect(url_for("dashboard"))
        flash("Email or password is incorrect.", "error")
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")
        if not name or not email or len(password) < 8:
            flash("Enter your name, a valid email, and a password of at least 8 characters.", "error")
        elif password != confirm:
            flash("Passwords do not match.", "error")
        else:
            db = get_db()
            try:
                cur = db.execute("INSERT INTO users(full_name,email,password_hash,role) VALUES(?,?,?,'student')",
                                 (name, email, generate_password_hash(password)))
                student_no = "DEMO-" + str(cur.lastrowid).zfill(4)
                db.execute("INSERT INTO students(user_id,student_no,program,semester,cgpa) VALUES(?,?,?,1,0)",
                           (cur.lastrowid, student_no, "BS Software Engineering"))
                db.commit()
                flash("Account created. You can sign in now.", "success")
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                db.rollback()
                flash("An account with that email already exists.", "error")
    return render_template("register.html")


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()
    flash("You have signed out.", "success")
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required
def dashboard():
    user = current_user()
    db = get_db()
    announcements = db.execute("SELECT * FROM announcements WHERE audience IN ('all',?) ORDER BY id DESC LIMIT 4",
                               (user["role"],)).fetchall()
    if user["role"] == "student":
        student = db.execute("SELECT * FROM students WHERE user_id=?", (user["id"],)).fetchone()
        if not student:
            abort(403)
        courses = db.execute("""
            SELECT c.*, e.status, u.full_name AS teacher_name
            FROM enrollments e JOIN courses c ON c.id=e.course_id
            LEFT JOIN teachers t ON t.id=c.teacher_id LEFT JOIN users u ON u.id=t.user_id
            WHERE e.student_id=? AND e.status IN ('enrolled','repeat') ORDER BY c.code
        """, (student["id"],)).fetchall()
        sessions = db.execute("""
            SELECT cs.*, c.code, c.title FROM class_sessions cs JOIN courses c ON c.id=cs.course_id
            JOIN enrollments e ON e.course_id=c.id WHERE e.student_id=? AND e.status IN ('enrolled','repeat')
            ORDER BY CASE cs.day_name WHEN 'Monday' THEN 1 WHEN 'Tuesday' THEN 2 WHEN 'Wednesday' THEN 3 WHEN 'Thursday' THEN 4 WHEN 'Friday' THEN 5 WHEN 'Saturday' THEN 6 ELSE 7 END, cs.start_time
        """, (student["id"],)).fetchall()
        next_class = next_class_for_schedule(sessions)
        voucher = db.execute("SELECT * FROM fee_vouchers WHERE student_id=? ORDER BY id DESC LIMIT 1", (student["id"],)).fetchone()
        assessment_count = db.execute("SELECT COUNT(*) AS n FROM marks WHERE student_id=?", (student["id"],)).fetchone()["n"]
        attendance_rows = db.execute("SELECT status FROM attendance WHERE student_id=?", (student["id"],)).fetchall()
        if attendance_rows:
            attended = sum(1 for r in attendance_rows if r["status"] == "present")
            attendance_pct = round(attended * 100 / len(attendance_rows))
        else:
            attendance_pct = 82
        advisor = []
        if student["cgpa"] < 2:
            advisor.append("Your CGPA is below 2.0. Review course feedback, meet your academic advisor, and set a weekly study plan.")
        if attendance_pct < 75:
            advisor.append("Your attendance is below the suggested 75% target. Check remaining sessions and speak to your teacher.")
        if not advisor:
            advisor.append("Keep a weekly revision routine, review assessment feedback, and check upcoming deadlines.")
        return render_template("student/dashboard.html", student=student, courses=courses, sessions=sessions,
                               voucher=voucher, announcements=announcements, attendance_pct=attendance_pct,
                               assessment_count=assessment_count, advisor=advisor, next_class=next_class)
    if user["role"] == "teacher":
        teacher = db.execute("SELECT * FROM teachers WHERE user_id=?", (user["id"],)).fetchone()
        courses = db.execute("SELECT * FROM courses WHERE teacher_id=? ORDER BY code", (teacher["id"],)).fetchall() if teacher else []
        sessions = db.execute("""SELECT cs.*,c.code,c.title FROM class_sessions cs JOIN courses c ON c.id=cs.course_id
                                 WHERE c.teacher_id=? ORDER BY cs.day_name,cs.start_time""", (teacher["id"],)).fetchall() if teacher else []
        # Automatically open roll call when a scheduled class is in progress and its attendance has not been saved today.
        now = karachi_now()
        active_session = None
        for item in sessions:
            if item["day_name"] != now.strftime("%A"):
                continue
            if item["start_time"] <= now.strftime("%H:%M") < item["end_time"]:
                saved = db.execute("SELECT 1 FROM attendance WHERE session_id=? AND class_date=? LIMIT 1",
                                   (item["id"], now.date().isoformat())).fetchone()
                if not saved:
                    active_session = item
                    break
        if active_session:
            return redirect(url_for("start_attendance", session_id=active_session["id"]))
        next_class = next_class_for_schedule(sessions)
        return render_template("teacher/dashboard.html", teacher=teacher, courses=courses, sessions=sessions, announcements=announcements, next_class=next_class)
    students_count = db.execute("SELECT COUNT(*) AS n FROM students").fetchone()["n"]
    teachers_count = db.execute("SELECT COUNT(*) AS n FROM teachers").fetchone()["n"]
    courses_count = db.execute("SELECT COUNT(*) AS n FROM courses").fetchone()["n"]
    policies = db.execute("SELECT * FROM academic_policies ORDER BY policy_key").fetchall()
    return render_template("admin/dashboard.html", students_count=students_count, teachers_count=teachers_count,
                           courses_count=courses_count, announcements=announcements, policies=policies)


@app.route("/profile")
@login_required
def profile():
    user = current_user()
    detail = None
    if user["role"] == "student":
        detail = get_db().execute("SELECT * FROM students WHERE user_id=?", (user["id"],)).fetchone()
    elif user["role"] == "teacher":
        detail = get_db().execute("SELECT * FROM teachers WHERE user_id=?", (user["id"],)).fetchone()
    return render_template("profile.html", detail=detail)


@app.route("/courses")
@role_required("student")
def courses():
    db = get_db()
    student = db.execute("SELECT * FROM students WHERE user_id=?", (session["user_id"],)).fetchone()
    available = db.execute("""
        SELECT c.*, CASE WHEN e.id IS NULL THEN 0 ELSE 1 END AS is_enrolled
        FROM courses c LEFT JOIN enrollments e ON e.course_id=c.id AND e.student_id=? AND e.status IN ('enrolled','repeat')
        WHERE c.active=1 ORDER BY c.code
    """, (student["id"],)).fetchall()
    return render_template("student/courses.html", available=available)


@app.route("/courses/<int:course_id>/enroll", methods=["POST"])
@role_required("student")
def enroll_course(course_id):
    db = get_db()
    student = db.execute("SELECT * FROM students WHERE user_id=?", (session["user_id"],)).fetchone()
    course = db.execute("SELECT * FROM courses WHERE id=? AND active=1", (course_id,)).fetchone()
    if not course:
        abort(404)
    enrolled_count = db.execute("SELECT COUNT(*) AS n FROM enrollments WHERE course_id=? AND status IN ('enrolled','repeat')", (course_id,)).fetchone()["n"]
    if enrolled_count >= course["capacity"]:
        flash("This demo course is at capacity.", "error")
    else:
        try:
            db.execute("INSERT INTO enrollments(student_id,course_id,status) VALUES(?,?, 'enrolled')", (student["id"], course_id))
            db.commit()
            audit("course_enroll", course["code"])
            flash("Course added to your demo timetable.", "success")
        except sqlite3.IntegrityError:
            db.execute("UPDATE enrollments SET status='enrolled' WHERE student_id=? AND course_id=?", (student["id"], course_id))
            db.commit()
            flash("Course enrollment updated.", "success")
    return redirect(url_for("courses"))


@app.route("/courses/<int:course_id>/drop", methods=["POST"])
@role_required("student")
def drop_course(course_id):
    db = get_db()
    student = db.execute("SELECT * FROM students WHERE user_id=?", (session["user_id"],)).fetchone()
    db.execute("UPDATE enrollments SET status='dropped' WHERE student_id=? AND course_id=?", (student["id"], course_id))
    db.commit()
    audit("course_drop", str(course_id))
    flash("Course dropped in the demo system.", "success")
    return redirect(url_for("courses"))


@app.route("/timetable")
@login_required
def timetable():
    user = current_user()
    db = get_db()
    if user["role"] == "student":
        student = db.execute("SELECT * FROM students WHERE user_id=?", (user["id"],)).fetchone()
        sessions = db.execute("""SELECT cs.*,c.code,c.title FROM class_sessions cs JOIN courses c ON c.id=cs.course_id
          JOIN enrollments e ON e.course_id=c.id WHERE e.student_id=? AND e.status IN ('enrolled','repeat')
          ORDER BY cs.day_name,cs.start_time""", (student["id"],)).fetchall()
    elif user["role"] == "teacher":
        teacher = db.execute("SELECT * FROM teachers WHERE user_id=?", (user["id"],)).fetchone()
        sessions = db.execute("""SELECT cs.*,c.code,c.title FROM class_sessions cs JOIN courses c ON c.id=cs.course_id
          WHERE c.teacher_id=? ORDER BY cs.day_name,cs.start_time""", (teacher["id"],)).fetchall()
    else:
        sessions = db.execute("""SELECT cs.*,c.code,c.title FROM class_sessions cs JOIN courses c ON c.id=cs.course_id
          ORDER BY cs.day_name,cs.start_time""").fetchall()
    return render_template("timetable.html", sessions=sessions)


@app.route("/attendance")
@role_required("student", "teacher", "admin")
def attendance():
    user = current_user()
    db = get_db()
    if user["role"] == "student":
        student = db.execute("SELECT * FROM students WHERE user_id=?", (user["id"],)).fetchone()
        rows = db.execute("""SELECT a.*,c.code,c.title,cs.day_name FROM attendance a JOIN class_sessions cs ON cs.id=a.session_id
          JOIN courses c ON c.id=cs.course_id WHERE a.student_id=? ORDER BY a.class_date DESC""", (student["id"],)).fetchall()
        return render_template("attendance.html", rows=rows, students=[], sessions=[])
    if user["role"] == "teacher":
        teacher = db.execute("SELECT * FROM teachers WHERE user_id=?", (user["id"],)).fetchone()
        sessions = db.execute("""SELECT cs.*,c.code,c.title FROM class_sessions cs JOIN courses c ON c.id=cs.course_id
          WHERE c.teacher_id=? ORDER BY cs.day_name,cs.start_time""", (teacher["id"],)).fetchall()
    else:
        sessions = db.execute("""SELECT cs.*,c.code,c.title FROM class_sessions cs JOIN courses c ON c.id=cs.course_id
          ORDER BY cs.day_name,cs.start_time""").fetchall()
    rows = db.execute("""SELECT a.*,u.full_name,st.student_no,c.code FROM attendance a
      JOIN students st ON st.id=a.student_id JOIN users u ON u.id=st.user_id
      JOIN class_sessions cs ON cs.id=a.session_id JOIN courses c ON c.id=cs.course_id
      ORDER BY a.class_date DESC LIMIT 100""").fetchall()
    return render_template("attendance.html", rows=rows, students=[], sessions=sessions)


@app.route("/attendance/start/<int:session_id>", methods=["GET", "POST"])
@role_required("teacher")
def start_attendance(session_id):
    db = get_db()
    teacher = db.execute("SELECT id FROM teachers WHERE user_id=?", (session["user_id"],)).fetchone()
    class_session = db.execute("""SELECT cs.*,c.code,c.title FROM class_sessions cs JOIN courses c ON c.id=cs.course_id
                                  WHERE cs.id=? AND c.teacher_id=?""", (session_id, teacher["id"])).fetchone()
    if not class_session:
        abort(404)
    students = db.execute("""SELECT st.id AS student_id,u.full_name,st.student_no FROM enrollments e
      JOIN students st ON st.id=e.student_id JOIN users u ON u.id=st.user_id
      WHERE e.course_id=? AND e.status IN ('enrolled','repeat') ORDER BY u.full_name""", (class_session["course_id"],)).fetchall()
    return render_template("teacher/roll_call.html", class_session=class_session, students=students, today=karachi_now().date().isoformat())


@app.route("/attendance/save", methods=["POST"])
@role_required("teacher")
def save_attendance():
    db = get_db()
    teacher = db.execute("SELECT id FROM teachers WHERE user_id=?", (session["user_id"],)).fetchone()
    session_id = request.form.get("session_id", type=int)
    class_date = request.form.get("class_date", karachi_now().date().isoformat())
    class_session = db.execute("""SELECT cs.id,c.id AS course_id FROM class_sessions cs JOIN courses c ON c.id=cs.course_id
      WHERE cs.id=? AND c.teacher_id=?""", (session_id, teacher["id"])).fetchone()
    if not class_session:
        abort(403)
    students = db.execute("SELECT st.id FROM enrollments e JOIN students st ON st.id=e.student_id WHERE e.course_id=? AND e.status IN ('enrolled','repeat')",
                          (class_session["course_id"],)).fetchall()
    for student in students:
        status = request.form.get(f"status_{student['id']}", "needs_review")
        if status not in {"present", "absent", "late", "needs_review"}:
            status = "needs_review"
        db.execute("""INSERT INTO attendance(session_id,student_id,class_date,status,reviewed_by)
          VALUES(?,?,?,?,?) ON CONFLICT(session_id,student_id,class_date) DO UPDATE SET status=excluded.status,reviewed_by=excluded.reviewed_by""",
          (session_id, student["id"], class_date, status, session["user_id"]))
    db.commit()
    audit("attendance_saved", f"Session {session_id}, date {class_date}")
    flash("Attendance saved. Teacher review is recorded for this demo.", "success")
    return redirect(url_for("attendance"))


@app.route("/results")
@role_required("student", "teacher", "admin")
def results():
    db = get_db()
    user = current_user()
    if user["role"] == "student":
        student = db.execute("SELECT * FROM students WHERE user_id=?", (user["id"],)).fetchone()
        rows = db.execute("""SELECT c.code,c.title,a.title AS assessment,a.category,a.max_marks,a.weight,m.marks_obtained
          FROM marks m JOIN assessments a ON a.id=m.assessment_id JOIN courses c ON c.id=a.course_id
          WHERE m.student_id=? ORDER BY c.code,a.id""", (student["id"],)).fetchall()
    else:
        rows = db.execute("""SELECT u.full_name,st.student_no,c.code,c.title,a.title AS assessment,a.category,a.max_marks,a.weight,m.marks_obtained
          FROM marks m JOIN students st ON st.id=m.student_id JOIN users u ON u.id=st.user_id
          JOIN assessments a ON a.id=m.assessment_id JOIN courses c ON c.id=a.course_id ORDER BY c.code,u.full_name""").fetchall()
    return render_template("results.html", rows=rows)


@app.route("/fees", methods=["GET", "POST"])
@role_required("student")
def fees():
    db = get_db()
    student = db.execute("SELECT * FROM students WHERE user_id=?", (session["user_id"],)).fetchone()
    voucher = db.execute("SELECT * FROM fee_vouchers WHERE student_id=? ORDER BY id DESC LIMIT 1", (student["id"],)).fetchone()
    if request.method == "POST":
        count = request.form.get("count", type=int)
        if count not in (2, 3):
            flash("Choose either 2 or 3 installments.", "error")
        elif not voucher:
            flash("No demo voucher is available for this account.", "error")
        else:
            db.execute("DELETE FROM installments WHERE voucher_id=?", (voucher["id"],))
            outstanding = max(0, voucher["total_amount"] - voucher["paid_amount"])
            each = round(outstanding / count, 2)
            from datetime import date, timedelta
            today = date.today()
            for i in range(count):
                amount = each if i < count - 1 else round(outstanding - each * (count - 1), 2)
                due = (today + timedelta(days=30 * (i + 1))).isoformat()
                db.execute("INSERT INTO installments(voucher_id,installment_no,amount,due_date,status) VALUES(?,?,?,?,?)",
                           (voucher["id"], i + 1, amount, due, "upcoming"))
            db.commit()
            audit("installment_plan_created", f"Voucher {voucher['voucher_no']}, count {count}")
            flash("Demo installment plan created. No real payment was taken.", "success")
            return redirect(url_for("fees"))
    installments = db.execute("SELECT * FROM installments WHERE voucher_id=? ORDER BY installment_no", (voucher["id"],)).fetchall() if voucher else []
    return render_template("fees.html", voucher=voucher, installments=installments)


@app.route("/transcript")
@role_required("student")
def transcript():
    db = get_db()
    user = current_user()
    student = db.execute("SELECT * FROM students WHERE user_id=?", (user["id"],)).fetchone()
    courses = db.execute("""SELECT c.code,c.title,c.credits,e.status FROM enrollments e JOIN courses c ON c.id=e.course_id
      WHERE e.student_id=? ORDER BY c.code""", (student["id"],)).fetchall()
    return render_template("transcript.html", student=student, courses=courses, print_view=True)


@app.route("/announcements")
@login_required
def announcements():
    user = current_user()
    rows = get_db().execute("SELECT * FROM announcements WHERE audience IN ('all',?) ORDER BY id DESC", (user["role"],)).fetchall()
    return render_template("announcements.html", rows=rows)


@app.route("/support", methods=["GET", "POST"])
@role_required("student")
def support():
    db = get_db()
    student = db.execute("SELECT * FROM students WHERE user_id=?", (session["user_id"],)).fetchone()
    if request.method == "POST":
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()
        if subject and message:
            db.execute("INSERT INTO support_tickets(student_id,subject,message) VALUES(?,?,?)", (student["id"], subject, message))
            db.commit()
            audit("support_ticket_created", subject)
            flash("Support ticket created in demo mode.", "success")
            return redirect(url_for("support"))
        flash("Please complete both fields.", "error")
    tickets = db.execute("SELECT * FROM support_tickets WHERE student_id=? ORDER BY id DESC", (student["id"],)).fetchall()
    return render_template("support.html", tickets=tickets)


@app.route("/admin/policies", methods=["POST"])
@role_required("admin")
def update_policy():
    key = request.form.get("policy_key", "")
    value = request.form.get("policy_value", "").strip()
    allowed = {"cgpa_warning_threshold", "attendance_target", "installment_options", "course_drop_deadline_days",
               "quiz_weight", "assignment_weight", "midterm_weight", "final_weight"}
    if key not in allowed or not value:
        flash("Invalid policy update.", "error")
    else:
        db = get_db()
        db.execute("UPDATE academic_policies SET policy_value=? WHERE policy_key=?", (value, key))
        db.commit()
        audit("policy_updated", f"{key}={value}")
        flash("Sample policy updated.", "success")
    return redirect(url_for("dashboard"))


@app.errorhandler(403)
def forbidden(_error):
    return render_template("error.html", code=403, message="You do not have permission to view this page."), 403


@app.errorhandler(404)
def not_found(_error):
    return render_template("error.html", code=404, message="The page or record was not found."), 404


if __name__ == "__main__":
    init_db()
    app.run(debug=os.environ.get("FLASK_DEBUG", "1") == "1")
