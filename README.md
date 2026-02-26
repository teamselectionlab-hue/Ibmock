# IB SA Mock Interview Bot
**Pareeksha Gurukul | Selection Lab | VGA**

A production-grade Telegram bot for conducting mock interviews with video answers,
admin evaluation, and branded PDF report generation.

---

## Features

### Student Side
- `/start` → Registration flow with back buttons at every step
- Name + Phone registration → Admin approval required
- Receives questions at scheduled time (default 4PM)
- Sends video answer directly in bot
- Receives branded PDF report with marks

### Admin Side (Bot Commands)
- `/admin` → Full inline admin panel
- Approve/reject student registrations
- Add/edit/delete questions with custom times
- Set default question send time
- Manually trigger next question
- Evaluate answers via inline buttons in private group
- Submit overall remarks → auto-generates + sends PDF

### Admin Web Panel (port 8080)
- Dashboard: students, interviews, pending approvals
- Manage questions with custom per-question timing
- Full evaluation form per student (marks 0–10 per question + feedback)
- Submit generates + sends PDF to student automatically

### Private Group
- Every video answer forwarded with full student details
- Inline 0–10 mark buttons under each video
- Optional feedback per answer
- Auto-detects when all answers evaluated → shows Submit Report button

---

## Setup

### 1. Create Bot
```
@BotFather → /newbot → copy token
```

### 2. Get Your Telegram ID
```
Search @userinfobot → /start → copy your ID
```

### 3. Create Private Group
```
Create a private Telegram group
Add your bot as admin with "Post Messages" permission
Get group ID: forward any group message to @userinfobot
```

### 4. Configure
```bash
cp .env.example .env
# Fill in all values in .env
```

### 5. Add Your Logo
```
Place your logo as: assets/logo.jpg
(Selection Lab logo included by default)
```

### 6. Deploy on Railway

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up

# Add PostgreSQL
railway add postgresql

# Set environment variables in Railway dashboard
# Copy all values from .env
```

### 6b. Run Locally
```bash
pip install -r requirements.txt
# Make sure PostgreSQL is running
python main.py
```

---

## Bot Commands

| Command   | Who       | Description |
|-----------|-----------|-------------|
| `/start`  | Students  | Register for mock interview |
| `/status` | Students  | Check interview progress |
| `/admin`  | Admin     | Open admin panel |

---

## Student Registration Flow

```
/start
  ↓
[Register for Mock Interview] button
  ↓
Enter Full Name → Confirm (⬅️ Back to re-enter)
  ↓
Share Phone Number → (⬅️ Back to name)
  ↓
Review Details → Confirm (✏️ Edit Name / Edit Phone)
  ↓
"Waiting for approval" message
  ↓
Admin receives notification → Approve/Reject
  ↓
Student notified of approval
```

---

## Interview Flow

```
Admin schedules questions (with times)
  ↓
Bot sends Q1 at scheduled time to all approved students
  ↓
Student records video → sends to bot
  ↓
Bot forwards to private group with full details + 0-10 marks keyboard
  ↓
Admin marks each answer (bot or web panel)
  ↓
All answers marked → "Submit Report" button appears
  ↓
Admin adds overall remarks → submits
  ↓
Bot generates branded PDF → sends to student
```

---

## Project Structure

```
interview-bot/
├── bot/
│   ├── handlers/
│   │   ├── registration.py   # Full reg flow with back buttons
│   │   ├── answers.py        # Video submission + group forwarding
│   │   └── admin.py          # All admin bot commands + eval callbacks
│   ├── states/states.py      # FSM states
│   ├── keyboards/keyboards.py# All keyboards with back buttons
│   └── middlewares/          # Rate limiting
├── db/
│   ├── models.py             # SQLAlchemy models
│   └── queries.py            # All DB operations
├── services/
│   ├── pdf_service.py        # Branded PDF generator (reportlab)
│   └── scheduler.py          # APScheduler question sender
├── admin/
│   ├── panel.py              # FastAPI admin web panel
│   └── templates/            # Jinja2 HTML templates
│       ├── login.html
│       ├── dashboard.html
│       ├── questions.html
│       └── evaluate.html
├── assets/logo.jpg           # Default logo (replace with yours)
├── temp/                     # Auto-cleaned temp PDFs
├── config.py
├── main.py                   # Runs bot + admin panel together
├── Dockerfile
├── railway.toml
└── requirements.txt
```

---

## Environment Variables

| Variable | Description |
|----------|-------------|
| `BOT_TOKEN` | Telegram bot token from @BotFather |
| `GROUP_ID` | Private group ID (with -100 prefix) |
| `ADMIN_IDS` | Your Telegram user ID(s), comma-separated |
| `DATABASE_URL` | PostgreSQL connection string |
| `ADMIN_PANEL_PASSWORD` | Web panel login password |
| `SECRET_KEY` | Random 32-char string for sessions |
| `DEFAULT_QUESTION_TIME` | Default send time e.g. `16:00` |
| `TIMEZONE` | e.g. `Asia/Kolkata` |

---

## Monthly Cost on Railway

| Service | Cost |
|---------|------|
| Bot service | ~$5/mo (Hobby plan) |
| PostgreSQL | ~$5/mo |
| **Total** | **~$10/mo** |
