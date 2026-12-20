# UIT Nexus — University Portal Demo

A local, responsive Flask + SQLite demo for a university portal with separate Student, Teacher, and Admin dashboards.

## Requirements
- Python 3.10+
- pip

## Run locally

### Windows
```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

The database is created automatically at `instance/portal.db` and populated with sample data on the first run.

## Demo accounts

| Role | Email | Password |
|---|---|---|
| Student | `student@uitnexus.demo` | `Student@123` |
| Teacher | `teacher@uitnexus.demo` | `Teacher@123` |
| Admin | `admin@uitnexus.demo` | `Admin@123` |

Additional student accounts:
- `hamza@uitnexus.demo` / `Student@123` (CGPA below 2.0, to demonstrate warning)
- `sara@uitnexus.demo` / `Student@123`

Registration is enabled for student accounts only. Teacher/admin accounts are seeded for demo purposes.

## Included in this stage
- Secure password hashing with Werkzeug
- Session-based login/logout
- Role-based route access
- SQLite database and sample records
- Separate responsive light-themed dashboards
- Course add/drop demo workflow
- Timetable and results views
- Teacher roll-call screen with manual review and browser speech-recognition enhancement where supported
- Demo fee installment plan generator (2 or 3 installments; no real payment)
- Student support tickets
- Admin-editable sample policy values
- Printable transcript view
- Announcements and profile pages
- Basic audit logs

## Important limitations
This is a **demo only** and is not connected to UIT's official systems. Teams import is simulated in this stage; no Microsoft API calls are made. Fee workflows do not process money. CGPA and marks are sample data. The speech feature depends on browser support and microphone permissions; teacher review is required before saving attendance.

## Before production
- Set a strong random `UIT_NEXUS_SECRET` environment variable.
- Turn off Flask debug mode (`FLASK_DEBUG=0`).
- Use HTTPS and set `HTTPS_ONLY=1`.
- Add CSRF protection, rate limiting, email verification, password reset, backups, deployment monitoring, and security review.
- Obtain university authorization and official data/integration specifications.
- Review legal, privacy, accessibility, and academic policy requirements.


## UI theme refresh
The interface uses a light, responsive visual theme inspired by UIT University blue (#0851A0), with restrained amber accents. The login layout is viewport-aware and uses compact spacing on small screens to minimize scrolling. Dashboard pages retain normal document scrolling, the sidebar can scroll independently on short screens, and the course catalogue includes a dedicated template with enroll/drop actions.


## Latest dashboard improvements
- UIT-inspired light theme with clearer blue accents and compact responsive cards.
- Live date, day, and time in Pakistan Standard Time (Asia/Karachi) in the signed-in portal header.
- Student dashboard shows the next timetable class, including course, room, date, start time, and time remaining.
- Teacher dashboard automatically opens roll call when a scheduled class is currently in progress and today's attendance has not yet been saved. The teacher still reviews and saves attendance manually; no attendance is silently marked.
- The clock follows the browser's live clock formatted for Pakistan time; make sure the device date/time is correct.
