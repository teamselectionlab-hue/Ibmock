import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN   = os.getenv("BOT_TOKEN")
GROUP_ID    = int(os.getenv("GROUP_ID", "0"))
ADMIN_IDS   = [int(x.strip()) for x in os.getenv("ADMIN_IDS", "0").split(",") if x.strip()]

DATABASE_URL           = os.getenv("DATABASE_URL", "postgresql+asyncpg://localhost/interviewbot")
ADMIN_PANEL_PASSWORD   = os.getenv("ADMIN_PANEL_PASSWORD", "changeme")
SECRET_KEY             = os.getenv("SECRET_KEY", "changeme-secret-32chars!!")

DEFAULT_QUESTION_TIME  = os.getenv("DEFAULT_QUESTION_TIME", "16:00")
TIMEZONE               = os.getenv("TIMEZONE", "Asia/Kolkata")

DEFAULT_LOGO_PATH      = "assets/logo.jpg"
BRAND_TITLE            = "IB SA MOCK Interview Evaluation"
BRAND_SUBTITLE         = "Mock Interview Question Analysis"
BRAND_TEAM             = "Pareeksha Gurukul, Selection Lab & VGA"
BRAND_SIGNATORIES      = "Ravi Sir & Nikki Ma'am"

MOTIVATIONAL_TEXT = (
    "Dear aspirants, you have what it takes to succeed! Your dedication, "
    "hard work, and preparation have brought you this far, and you're ready "
    "for the final leap. Every challenge you've overcome has made you stronger. "
    "Believe in your abilities – you are capable of achieving greatness. "
    "Success is not just a possibility, it's your destiny.\n\n"
    "As you approach your examination, remember to stay calm, confident, and "
    "focused. Trust in your preparation, manage your time wisely, and approach "
    "each question with a clear mind. You have earned this moment.\n\n"
    "We believe in you, and we know you will make us proud!"
)

GRADE_MAP = {
    (9, 10): "Excellent",
    (7,  8): "Good",
    (5,  6): "Average",
    (3,  4): "Below Average",
    (0,  2): "Poor",
}

def get_grade(marks: int) -> str:
    for (lo, hi), label in GRADE_MAP.items():
        if lo <= marks <= hi:
            return label
    return "N/A"
