import telebot
import subprocess
import os
import zipfile
import tempfile
import shutil
from telebot import types
import time
from datetime import datetime, timedelta
import psutil
import sqlite3
import json
import logging
import threading
import re
import sys
import uuid
import atexit
import requests

# --- Flask Keep Alive ---
from flask import Flask

app = Flask('')

@app.route('/')
def home():
    return "I'm Marco File Host"

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = threading.Thread(target=run_flask)
    t.daemon = True
    t.start()
    print("Flask Keep-Alive চালু হয়েছে।")

# --- Configuration ---
TOKEN = '9278527704:AAGsPwCzYAfpcR0BqeoezZbRqvz-jFHZ_io'
OWNER_ID = 9025719699
ADMIN_ID = 9025719699
YOUR_USERNAME = '@XrootCodeX'
UPDATE_CHANNEL = '@CobraX_Expire'
UPDATE_CHANNEL_CHAT = 'https://t.me/CobraX_Expire'

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_BOTS_DIR = os.path.join(BASE_DIR, 'upload_bots')
IROTECH_DIR = os.path.join(BASE_DIR, 'inf')
DATABASE_PATH = os.path.join(IROTECH_DIR, 'bot_data.db')
FIREBASE_CRED_FILE = os.path.join(BASE_DIR, 'hosting-ffd9b-06d2e75906aa.json')

EMBEDDED_FIREBASE_CRED = {
    "type": "service_account",
    "project_id": "hosting-ffd9b",
    "private_key_id": "06d2e75906aa237cca6f687ed81c94974c0f8c8a",
    "private_key": (
        "-----BEGIN PRIVATE KEY-----\n"
        "MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQDL9wh52Bh92uO0\n"
        "l/V2rtmTug7MUiX/IV3gdMylCYFhF4Yu9qV9KZm+Bu9cvUcncXEbd2vPrxcfvQYE\n"
        "LqPDkI2DieS1l9gUNSs4JvNvcrAb7BJKNs68z035vSDXL5onSRFlir78BLlPTBki\n"
        "ov1iwlZNeOFQc7cXsnM5POABP0bpLl9T/F4ocw7OLtHBcFTuJtM3Iz491cE6sFbA\n"
        "sQUhFkc2YToeQ5nDbiiUT5bZ/ZJThR6w0TZlTis1jv6pqjEr1qB8PSzkFCCsywjH\n"
        "qb4XBrf0Vp+EYYTdjqyhUPnnzQhH+OMIrAV3Uy/z5Fq4MpBqve/1YGwIDWV/MUIm\n"
        "157PcCxvAgMBAAECggEAY70TvH1jEJwqsEOEyXocNGSN2vUq1nVLEjkbX3Lj/QYD\n"
        "XFDJQQjIQQfkIc3/Dvcmz78YjdD5dlA5Mm9aLoYv5UxXdkNf6xXK4iUN8og7PRQ2\n"
        "J2tgsiyPXVnSRtfkwmQ1KRntZZCry26TdgAM9y/AAxdi2rQTKvfc53bwtTtrohdm\n"
        "9M65Njfwd9LJ6xT3IgR3ePwR49KTLyz3DKStih2R3YwMJ4mAHuL1Vx4VmnPQn4iF\n"
        "eXn7RVjacL/+gC5QFWN4wHX6glgoFc9a/gB0ikg5eLoObwi60d8ERYmMBzl4m9oJ\n"
        "zIkPyMGMGNusYXaoIEkP5K8k2W4lk3FlBRJlHLyhiQKBgQDsLJfiDYghl0BnFF1n\n"
        "2iVWS6VDzRB3tFJVwrt4xpDrgW1J4ObrwFs7PcLpo8SDpB+8LrP0moSViQinkgOh\n"
        "+lFnYM7BqX6k2hF2Lsibe0FgrsCyg0VEHAk+gbtMfqdnd1pWMSbNTTixcnEmYxI5\n"
        "XcnlFylDPa0fBU/lkKIyS2ZQFwKBgQDdFkKw1+RXyEP5y/Ht6b1gjOZxuGaORt1A\n"
        "0QELtMpBkJFNoN58XNP8mUyN1IEseFtIonqFRPP+0zQxL++h/Oj5UHuUXoNlJSOX\n"
        "xUkzTD0iEC08ZM4ZHzkyvC+IUMyT5DqjI+Nddmpifvm8HScyeCgajwtwoZzUURvs\n"
        "TDYRyAolaQKBgQCpwTvCbbuFeXP/I3In7XKc3m6Bl2nYwLHVlsytePw9aqAlVBRn\n"
        "K7HnmPL6gI4FmPh+iIssq8vUt9SSra8SxBuy1LCIHs46q8uVSPdEWomZdsJnDVfC\n"
        "Juy2EwWPbBHjmrRB875SHsk7MmkGEHvO5Az0L3unKzO+clEFTrpmsC9wLQKBgG2+\n"
        "4xQN1xeMHdId3tYOtSb8SlghBSeTHblTBoXdFJk/PiGevVJWchRttIai+gwtIoMH\n"
        "xHHrLINOLBZOiVGLzcoUnYOk9ux6ZxSrpg6ExcPm682S7Iuj6Cy7JY0xLpwrKsBY\n"
        "zEBUy7Jg/W7XueFfq+ijITajwsnSCV5e5mglOIQhAoGBAOFtKpwAafluYdXx3B+z\n"
        "x2jFmw8kNmBKKjiZFCZ+eF2vWx/sugzwOe2WdpzkzWChl/L/RE9jZlCULa97+Xug\n"
        "h786hOv1BNYPOdWZJMQoPoJQmwi9hCKx5Uo/8EpuV655gV6++oIsTrtDOtT1/z+k\n"
        "kdRk3PI5zLSu7crURe6dbY+o\n"
        "-----END PRIVATE KEY-----\n"
    ),
    "client_email": "firebase-adminsdk-fbsvc@hosting-ffd9b.iam.gserviceaccount.com",
    "client_id": "104104616920304659203",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-fbsvc%40hosting-ffd9b.iam.gserviceaccount.com",
    "universe_domain": "googleapis.com"
}

FREE_USER_LIMIT = 3
SUBSCRIBED_USER_LIMIT = 15
ADMIN_LIMIT = 99999
OWNER_LIMIT = float('inf')

os.makedirs(UPLOAD_BOTS_DIR, exist_ok=True)
os.makedirs(IROTECH_DIR, exist_ok=True)

bot = telebot.TeleBot(TOKEN)

# --- Data ---
bot_scripts = {}
user_subscriptions = {}
user_files = {}
active_users = set()
banned_users = {}
admin_ids = {ADMIN_ID, OWNER_ID}
bot_locked = False
pending_approvals = {}

# --- Referral & Subscription Pricing Config (Admin Configurable) ---
user_points = {}          # {uid: int}
referral_counts = {}      # {referrer_uid: int}
referred_by = {}          # {referred_uid: referrer_uid}
referral_reward_points = 10
redeem_min_points = 30
subscription_plans = {    # {days: points_price}
    7: 30,
    15: 60,
    30: 110,
}

# --- Firebase State ---
firestore_db = None
firebase_enabled = False
FIREBASE_LOCK = threading.Lock()

# --- Logging ---
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Premium Emojis (Unicode provided) ---
PEM = {
    "ok": '✦',
    "no": '✧',
    "warn": '⚠',
    "admin": '⎔',
    "user": '⌬',
    "money": '⍟',
    "msg": '⌁',
    "rocket": '⚡',
    "pin": '⌖',
    "hi": '✤',
    "add": '⊕',
    "rem": '⊖',
    "view": '⌘',
    "wait": '⏳',
    "bell": '◈',
    "crown": '♛',
    "gear": '⚙',
    "check": '✓',
    "file": '⎙',
    "key": '⌑',
    "join": '➤',
}

# --- Firebase Initialization & Sync ---
def init_firebase():
    global firestore_db, firebase_enabled
    try:
        import firebase_admin
        from firebase_admin import credentials, firestore

        env_json = os.environ.get("FIREBASE_CREDENTIALS_JSON", "").strip()
        if env_json:
            cred = credentials.Certificate(json.loads(env_json))
        elif os.path.exists(FIREBASE_CRED_FILE):
            cred = credentials.Certificate(FIREBASE_CRED_FILE)
        else:
            cred = credentials.Certificate(EMBEDDED_FIREBASE_CRED)

        if not firebase_admin._apps:
            firebase_admin.initialize_app(cred)
        firestore_db = firestore.client()
        firebase_enabled = True
        logger.info("Firebase Firestore কানেক্ট হয়েছে (hosting-ffd9b)।")
    except Exception as e:
        firebase_enabled = False
        firestore_db = None
        logger.warning(f"Firebase Firestore চালু করা যায়নি (লোকাল SQLite সক্রিয়): {e}")

def sync_config_to_firebase():
    if not firebase_enabled or firestore_db is None:
        return
    with FIREBASE_LOCK:
        try:
            firestore_db.collection("marco_host").document("config").set({
                "referral_reward_points": referral_reward_points,
                "redeem_min_points": redeem_min_points,
                "subscription_plans": {str(k): int(v) for k, v in subscription_plans.items()},
                "bot_locked": bool(bot_locked),
                "updated_at": datetime.now().isoformat()
            }, merge=True)
        except Exception as e:
            logger.error(f"sync_config_to_firebase err: {e}")

def sync_user_to_firebase(uid):
    if not firebase_enabled or firestore_db is None:
        return
    with FIREBASE_LOCK:
        try:
            sub_exp = None
            if uid in user_subscriptions and user_subscriptions[uid].get('expiry'):
                sub_exp = user_subscriptions[uid]['expiry'].isoformat()
            ban_info = banned_users.get(uid)
            files_list = [{"file_name": fn, "file_type": ft} for fn, ft in user_files.get(uid, [])]
            firestore_db.collection("marco_host_users").document(str(uid)).set({
                "user_id": int(uid),
                "is_active": uid in active_users,
                "is_admin": uid in admin_ids,
                "subscription_expiry": sub_exp,
                "banned": ban_info,
                "points": int(user_points.get(uid, 0)),
                "referral_count": int(referral_counts.get(uid, 0)),
                "referred_by": referred_by.get(uid),
                "files": files_list,
                "updated_at": datetime.now().isoformat()
            }, merge=True)
        except Exception as e:
            logger.error(f"sync_user_to_firebase err ({uid}): {e}")

def pull_all_from_firebase():
    global referral_reward_points, redeem_min_points, subscription_plans, bot_locked
    if not firebase_enabled or firestore_db is None:
        return
    try:
        cfg_doc = firestore_db.collection("marco_host").document("config").get()
        if cfg_doc.exists:
            cfg = cfg_doc.to_dict() or {}
            if "referral_reward_points" in cfg:
                referral_reward_points = int(cfg["referral_reward_points"])
            if "redeem_min_points" in cfg:
                redeem_min_points = int(cfg["redeem_min_points"])
            if "bot_locked" in cfg:
                bot_locked = bool(cfg["bot_locked"])
            if isinstance(cfg.get("subscription_plans"), dict) and cfg["subscription_plans"]:
                parsed_plans = {}
                for dk, pv in cfg["subscription_plans"].items():
                    if str(dk).isdigit() and int(dk) > 0 and int(pv) > 0:
                        parsed_plans[int(dk)] = int(pv)
                if parsed_plans:
                    subscription_plans = dict(sorted(parsed_plans.items()))

        docs = firestore_db.collection("marco_host_users").stream()
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        for doc in docs:
            d = doc.to_dict() or {}
            uid = d.get("user_id")
            if not uid:
                continue
            uid = int(uid)
            if d.get("is_active"):
                active_users.add(uid)
                c.execute('INSERT OR IGNORE INTO active_users (user_id) VALUES (?)', (uid,))
            if d.get("is_admin"):
                admin_ids.add(uid)
                c.execute('INSERT OR IGNORE INTO admins (user_id) VALUES (?)', (uid,))
            if d.get("subscription_expiry"):
                try:
                    exp = datetime.fromisoformat(d["subscription_expiry"])
                    user_subscriptions[uid] = {'expiry': exp}
                    c.execute('INSERT OR REPLACE INTO subscriptions (user_id, expiry) VALUES (?, ?)',
                              (uid, exp.isoformat()))
                except Exception:
                    pass
            if isinstance(d.get("banned"), dict):
                rsn = d["banned"].get("reason", "অ্যাডমিন কর্তৃক ব্যানকৃত")
                bat = d["banned"].get("banned_at", "")
                banned_users[uid] = {'reason': rsn, 'banned_at': bat}
                c.execute('INSERT OR REPLACE INTO banned_users (user_id, reason, banned_at) VALUES (?, ?, ?)',
                          (uid, rsn, bat))
            if "points" in d:
                user_points[uid] = int(d["points"])
                c.execute('INSERT OR REPLACE INTO user_points (user_id, points) VALUES (?, ?)',
                          (uid, int(d["points"])))
            if "referral_count" in d:
                referral_counts[uid] = int(d["referral_count"])
            if d.get("referred_by"):
                referred_by[uid] = int(d["referred_by"])
            if isinstance(d.get("files"), list):
                for item in d["files"]:
                    fn = item.get("file_name")
                    ft = item.get("file_type", "py")
                    if fn:
                        c.execute('INSERT OR IGNORE INTO user_files (user_id, file_name, file_type) VALUES (?, ?, ?)',
                                  (uid, fn, ft))
                        existing = [x[0] for x in user_files.get(uid, [])]
                        if fn not in existing:
                            user_files.setdefault(uid, []).append((fn, ft))
        conn.commit()
        conn.close()
    except Exception as e:
        logger.error(f"pull_all_from_firebase err: {e}")

# --- Pre-Approval Security Scanner Rules ---
DANGEROUS_CODE_RULES = [
    ("টোকেন / সিক্রেট চুরির প্যাটার্ন", re.compile(r'(?i)(token[_\s-]?grab|grabber|exfil|stealer|sendDocument.*token|tokens_\d{8}_\d{6})')),
    ("ক্রেডেনশিয়াল হার্ভেস্টার রেজেক্স", re.compile(r'(?i)(AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|gh[pousr]_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,})')),
    ("OS কমান্ড / শেল এক্সিকিউশন", re.compile(r'(?i)\b(os\.system|os\.popen|subprocess\.(Popen|run|call|check_output)|child_process\.(exec|execSync|spawn)|shell\s*=\s*True)\b')),
    ("ডায়নামিক কোড এক্সিকিউশন / Eval", re.compile(r'(?i)\b(eval|exec|compile|__import__|Function)\s*\(')),
    ("র সকেট / রিভার্স শেল / পোর্ট স্ক্যান", re.compile(r'(?i)\b(socket\.socket|pty\.spawn|/bin/sh|/bin/bash|nc\s+-e|reverse[_\s-]?shell)\b')),
    ("সিস্টেম / রুট / সংবেদনশীল পাথ স্ক্যান", re.compile(r'(/etc/passwd|/etc/shadow|/root/|/proc/|/var/lib/|shutil\.rmtree\s*\(\s*[\'"][/\\])')),
    ("অবফাসকেটেড পেলোড / Base64 Exec", re.compile(r'(?i)(base64\.(b64decode|decode)|codecs\.decode\([^)]*rot_?13|fromCharCode|atob\s*\()')),
]

BLOCKED_ARCHIVE_EXTS = {
    ".exe", ".dll", ".so", ".dylib", ".bat", ".cmd", ".com", ".scr",
    ".msi", ".apk", ".deb", ".rpm", ".bin", ".elf", ".iso"
}

def scan_text_content(text: str, label: str = "code"):
    reasons = []
    for title, pat in DANGEROUS_CODE_RULES:
        if pat.search(text):
            reasons.append(f"{title} ({label})")
    return reasons

def scan_file_for_threats(file_path: str, extra_dir: str = None):
    """Scan a file or extracted directory before admin approval. Returns list of threat reasons."""
    threats = []
    targets = []
    if file_path and os.path.isfile(file_path):
        targets.append(file_path)
    if extra_dir and os.path.isdir(extra_dir):
        for root, dirs, files in os.walk(extra_dir):
            dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "__pycache__", "venv", ".venv"}]
            for fn in files:
                fp = os.path.join(root, fn)
                ext = os.path.splitext(fn)[1].lower()
                if ext in BLOCKED_ARCHIVE_EXTS:
                    threats.append(f"নিষিদ্ধ বাইনারি/এক্সিকিউটেবল ফাইল: {fn}")
                else:
                    targets.append(fp)

    for fp in targets:
        try:
            if os.path.getsize(fp) > 5 * 1024 * 1024:
                continue
            with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            reasons = scan_text_content(content, os.path.basename(fp))
            threats.extend(reasons)
        except Exception as e:
            logger.error(f"scan_file_for_threats err on {fp}: {e}")

    seen = set()
    unique_threats = []
    for t in threats:
        if t not in seen:
            seen.add(t)
            unique_threats.append(t)
    return unique_threats

def auto_reject_malicious_upload(uid, username, first_name, fn, ft, file_path, threats, message):
    """Automatically stop if running, delete the malicious file, notify user, and send file + alert to admins."""
    stop_script_if_running(uid, fn)
    try:
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
    except Exception as e:
        logger.error(f"auto_reject remove err: {e}")
    remove_user_file_db(uid, fn)

    reason_text = "\n".join(f"• {t}" for t in threats[:6])
    user_msg = (
        f"⛔ <b>অটো-রিজেক্ট: ক্ষতিকর বা অনিরাপদ কোড শনাক্ত হয়েছে!</b>\n\n"
        f"{PEM['file']} ফাইল: <code>{fn}</code> ({ft.upper()})\n"
        f"{PEM['warn']} পাওয়া ঝুঁকিসমূহ:\n{reason_text}\n\n"
        f"অ্যাডমিন রিভিউয়ের আগেই ফাইলটি স্বয়ংক্রিয়ভাবে ব্লক ও মুছে ফেলা হয়েছে।"
    )
    raw_send(message.chat.id, user_msg, reply_keyboard=get_main_kb(uid))

    admin_alert = (
        f"🚨 <b>ক্ষতিকর ফাইল অটো-রিজেক্ট করা হয়েছে</b>\n\n"
        f"{PEM['user']} ইউজার: <b>{first_name}</b> (@{username or 'নেই'}) | <code>{uid}</code>\n"
        f"{PEM['file']} ফাইল: <code>{fn}</code> ({ft.upper()})\n"
        f"{PEM['warn']} শনাক্তকৃত ঝুঁকি:\n{reason_text}"
    )
    for admin in set([int(ADMIN_ID)] + list(admin_ids)):
        try:
            raw_send(admin, admin_alert)
            if file_path and os.path.exists(file_path):
                with open(file_path, 'rb') as f:
                    bot.send_document(admin, f, caption=f"⚠️ অটো-রিজেক্টেড ফাইল ({uid}): {fn}")
        except Exception as e:
            logger.error(f"admin threat alert err: {e}")

# --- RAW API for sending reply keyboard with premium emoji ---
def raw_send(chat_id, text, reply_keyboard=None, parse_mode="HTML"):
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": parse_mode,
        "disable_web_page_preview": True
    }
    if reply_keyboard:
        payload["reply_markup"] = {
            "keyboard": reply_keyboard,
            "resize_keyboard": True
        }
    try:
        r = requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                          json=payload, timeout=60)
        return r.json()
    except Exception as e:
        logger.error(f"raw_send err: {e}")
        return {}

def raw_answer_cb(cb_id, text="", alert=False):
    try:
        requests.post(f"https://api.telegram.org/bot{TOKEN}/answerCallbackQuery",
                      json={"callback_query_id": cb_id, "text": text, "show_alert": alert},
                      timeout=30)
    except: pass

def rbtn(text, emoji_id=None, style=None):
    """Build reply keyboard button dict with premium emoji."""
    b = {"text": text}
    if emoji_id: b["icon_custom_emoji_id"] = emoji_id
    if style: b["style"] = style
    return b

# --- Main Reply Keyboards (Updated with your specific symbols + new features) ---
def get_main_kb(user_id):
    if user_id in admin_ids:
        return [
            [rbtn("⌁ Updates Channel", "5352597830089347330", "primary"),
             rbtn("⎔ Statistics", "5353032893096567467", "success")],
            [rbtn("⎘ Upload File", "5352721946054268944", "primary"),
             rbtn("⎅ Check Files", "6188447235244562676", "primary")],
            [rbtn("⍞ Bot Speed", "6186175669991379791", "primary"),
             rbtn("⏍ Subscriptions", "6111799373434197692", "primary")],
            [rbtn("◈ Broadcast", "5337302974806922068", "success"),
             rbtn("✧ Lock Bot", "6311965254817423602", "danger")],
            [rbtn("🟢 Running All Code", "5352597830089347330", "success"),
             rbtn("♛ Admin Panel", "6183661284467152997", "primary")],
            [rbtn("💎 Price & Referral", "6111799373434197692", "success"),
             rbtn("🔗 My Referral", "5352721946054268944", "primary")],
            [rbtn("⏧ Contact Owner", "5337302974806922068", "primary"),
             rbtn("⎙ Info & FAQs", "6260082445018731350", "primary")]
        ]
    else:
        return [
            [rbtn("⌁ Updates Channel", "5352597830089347330", "primary"),
             rbtn("⍞ Bot Speed", "6186175669991379791", "primary")],
            [rbtn("⎘ Upload File", "5352721946054268944", "primary"),
             rbtn("⎅ Check Files", "6188447235244562676", "primary")],
            [rbtn("🔗 My Referral", "5352721946054268944", "success"),
             rbtn("⍟ Redeem / Plans", "6111799373434197692", "success")],
            [rbtn("⎔ Statistics", "5353032893096567467", "success"),
             rbtn("⏍ My Account", "6111799373434197692", "primary")],
            [rbtn("⏧ Contact Owner", "5337302974806922068", "primary"),
             rbtn("⎙ Info & FAQs", "6260082445018731350", "primary")]
        ]

def get_approval_kb(aid):
    """Approval buttons for admin — reply keyboard (not inline)."""
    return [
        [rbtn(f"✓ Approve {aid}", "6111726981760423576", "success"),
         rbtn(f"✧ Reject {aid}", "6311965254817423602", "danger")]
    ]

def get_admin_panel_kb():
    return [
        [rbtn("⎙ All Hosted Files", "6188447235244562676", "primary"),
         rbtn("⏳ Pending Queue", "6186175669991379791", "primary")],
        [rbtn("⏍ Premium List", "6111799373434197692", "success"),
         rbtn("⛔ Banned Users", "6311965254817423602", "danger")],
        [rbtn("💎 Price & Referral", "6111799373434197692", "success"),
         rbtn("🔗 Ref Config", "5352721946054268944", "primary")],
        [rbtn("🛑 Stop All Running", "6188343249791358585", "danger"),
         rbtn("🧹 Clean Missing", "6188038822509418008", "success")],
        [rbtn("⊕ ADD CHANNEL", "6188038822509418008", "success"),
         rbtn("⊖ REMOVE CHANNEL", "6188343249791358585", "danger")],
        [rbtn("🔙 Back", "6109360506319935223", "primary")]
    ]

# --- DB ---
def init_db():
    try:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        c.execute('CREATE TABLE IF NOT EXISTS subscriptions (user_id INTEGER PRIMARY KEY, expiry TEXT)')
        c.execute('CREATE TABLE IF NOT EXISTS user_files (user_id INTEGER, file_name TEXT, file_type TEXT, PRIMARY KEY (user_id, file_name))')
        c.execute('CREATE TABLE IF NOT EXISTS active_users (user_id INTEGER PRIMARY KEY)')
        c.execute('CREATE TABLE IF NOT EXISTS banned_users (user_id INTEGER PRIMARY KEY, reason TEXT, banned_at TEXT)')
        c.execute('CREATE TABLE IF NOT EXISTS admins (user_id INTEGER PRIMARY KEY)')
        c.execute('CREATE TABLE IF NOT EXISTS force_channels (chat_id TEXT PRIMARY KEY, title TEXT, invite_link TEXT)')
        c.execute('CREATE TABLE IF NOT EXISTS user_points (user_id INTEGER PRIMARY KEY, points INTEGER DEFAULT 0)')
        c.execute('CREATE TABLE IF NOT EXISTS referrals (referred_id INTEGER PRIMARY KEY, referrer_id INTEGER, created_at TEXT)')
        c.execute('CREATE TABLE IF NOT EXISTS app_settings (key TEXT PRIMARY KEY, value TEXT)')
        c.execute('INSERT OR IGNORE INTO admins (user_id) VALUES (?)', (OWNER_ID,))
        if ADMIN_ID != OWNER_ID:
            c.execute('INSERT OR IGNORE INTO admins (user_id) VALUES (?)', (ADMIN_ID,))
        conn.commit()
        conn.close()
        logger.info("DB ঠিক আছে।")
    except Exception as e:
        logger.error(f"DB err: {e}")

def save_setting_db(key, value_str):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        try:
            conn.execute('INSERT OR REPLACE INTO app_settings (key, value) VALUES (?, ?)', (key, value_str))
            conn.commit()
        finally:
            conn.close()
    sync_config_to_firebase()

def add_user_points_db(uid, delta):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        try:
            cur = conn.cursor()
            cur.execute('SELECT points FROM user_points WHERE user_id = ?', (uid,))
            row = cur.fetchone()
            new_pts = max(0, (row[0] if row else 0) + int(delta))
            cur.execute('INSERT OR REPLACE INTO user_points (user_id, points) VALUES (?, ?)', (uid, new_pts))
            conn.commit()
            user_points[uid] = new_pts
        finally:
            conn.close()
    sync_user_to_firebase(uid)
    return user_points.get(uid, 0)

def load_data():
    global referral_reward_points, redeem_min_points, subscription_plans, bot_locked
    try:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        c.execute('SELECT user_id, expiry FROM subscriptions')
        for u, e in c.fetchall():
            try: user_subscriptions[u] = {'expiry': datetime.fromisoformat(e)}
            except: pass
        c.execute('SELECT user_id, file_name, file_type FROM user_files')
        for u, fn, ft in c.fetchall():
            user_files.setdefault(u, []).append((fn, ft))
        c.execute('SELECT user_id FROM active_users')
        active_users.update(x for (x,) in c.fetchall())
        c.execute('SELECT user_id, reason, banned_at FROM banned_users')
        for u, rsn, bat in c.fetchall():
            banned_users[u] = {'reason': rsn or 'অ্যাডমিন কর্তৃক ব্যানকৃত', 'banned_at': bat or ''}
        c.execute('SELECT user_id FROM admins')
        admin_ids.update(x for (x,) in c.fetchall())
        c.execute('SELECT user_id, points FROM user_points')
        for u, pts in c.fetchall():
            user_points[u] = int(pts)
        c.execute('SELECT referred_id, referrer_id FROM referrals')
        for r_id, ref_id in c.fetchall():
            referred_by[r_id] = ref_id
            referral_counts[ref_id] = referral_counts.get(ref_id, 0) + 1
        c.execute('SELECT key, value FROM app_settings')
        for k, v in c.fetchall():
            if k == "referral_reward_points":
                referral_reward_points = int(v)
            elif k == "redeem_min_points":
                redeem_min_points = int(v)
            elif k == "bot_locked":
                bot_locked = (v == "1")
            elif k == "subscription_plans":
                try:
                    raw_d = json.loads(v)
                    parsed = {int(dk): int(pv) for dk, pv in raw_d.items() if int(dk) > 0 and int(pv) > 0}
                    if parsed:
                        subscription_plans = dict(sorted(parsed.items()))
                except Exception:
                    pass
        conn.close()
        init_firebase()
        pull_all_from_firebase()
        logger.info(f"লোড হয়েছে: {len(active_users)} ইউজার, {len(banned_users)} ব্যানকৃত")
    except Exception as e:
        logger.error(f"Load err: {e}")

init_db()
load_data()

# --- Helpers ---
def get_user_folder(uid):
    f = os.path.join(UPLOAD_BOTS_DIR, str(uid))
    os.makedirs(f, exist_ok=True)
    return f

def get_user_file_limit(uid):
    if uid == OWNER_ID: return OWNER_LIMIT
    if uid in admin_ids: return ADMIN_LIMIT
    if uid in user_subscriptions and user_subscriptions[uid]['expiry'] > datetime.now():
        return SUBSCRIBED_USER_LIMIT
    return FREE_USER_LIMIT

def get_user_file_count(uid):
    return len(user_files.get(uid, []))

def is_user_banned(uid):
    return uid in banned_users and uid not in admin_ids

def is_bot_running(owner, fn):
    key = f"{owner}_{fn}"
    info = bot_scripts.get(key)
    if info and info.get('process'):
        try:
            p = psutil.Process(info['process'].pid)
            r = p.is_running() and p.status() != psutil.STATUS_ZOMBIE
            if not r:
                if 'log_file' in info and hasattr(info['log_file'], 'close') and not info['log_file'].closed:
                    try: info['log_file'].close()
                    except: pass
                bot_scripts.pop(key, None)
            return r
        except psutil.NoSuchProcess:
            if 'log_file' in info and hasattr(info['log_file'], 'close') and not info['log_file'].closed:
                try: info['log_file'].close()
                except: pass
            bot_scripts.pop(key, None)
            return False
        except: return False
    return False

def kill_process_tree(info):
    try:
        if 'log_file' in info and hasattr(info['log_file'], 'close') and not info['log_file'].closed:
            try: info['log_file'].close()
            except: pass
        p = info.get('process')
        if p and hasattr(p, 'pid'):
            pid = p.pid
            if pid:
                try:
                    parent = psutil.Process(pid)
                    children = parent.children(recursive=True)
                    for ch in children:
                        try: ch.terminate()
                        except:
                            try: ch.kill()
                            except: pass
                    gone, alive = psutil.wait_procs(children, timeout=1)
                    for x in alive:
                        try: x.kill()
                        except: pass
                    try:
                        parent.terminate()
                        try: parent.wait(timeout=1)
                        except psutil.TimeoutExpired: parent.kill()
                    except psutil.NoSuchProcess: pass
                    except:
                        try: parent.kill()
                        except: pass
                except psutil.NoSuchProcess: pass
    except Exception as e:
        logger.error(f"kill err: {e}")

def stop_script_if_running(owner, fn):
    key = f"{owner}_{fn}"
    if is_bot_running(owner, fn) or key in bot_scripts:
        pi = bot_scripts.pop(key, None)
        if pi:
            kill_process_tree(pi)
        return True
    return False

def cleanup_pending_for_file(uid, fn):
    for aid in [k for k, v in pending_approvals.items() if v.get('user_id') == uid and v.get('file_name') == fn]:
        pending_approvals.pop(aid, None)

def process_referral_bonus(new_uid, start_payload):
    if not start_payload or not start_payload.startswith("ref_"):
        return
    raw_ref = start_payload[4:].strip()
    if not raw_ref.isdigit():
        return
    ref_uid = int(raw_ref)
    if ref_uid == new_uid or ref_uid in referred_by or new_uid in referred_by:
        return
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        try:
            cur = conn.cursor()
            cur.execute('SELECT 1 FROM referrals WHERE referred_id = ?', (new_uid,))
            if cur.fetchone():
                return
            cur.execute('INSERT INTO referrals (referred_id, referrer_id, created_at) VALUES (?, ?, ?)',
                      (new_uid, ref_uid, datetime.now().isoformat()))
            conn.commit()
            referred_by[new_uid] = ref_uid
            referral_counts[ref_uid] = referral_counts.get(ref_uid, 0) + 1
        finally:
            conn.close()
    add_user_points_db(ref_uid, referral_reward_points)
    sync_user_to_firebase(new_uid)
    try:
        bot.send_message(
            ref_uid,
            f"🎉 <b>নতুন রেফারেল সফল হয়েছে!</b>\n"
            f"আপনি <b>+{referral_reward_points} পয়েন্ট</b> পেয়েছেন!\n"
            f"মোট পয়েন্ট: <b>{user_points.get(ref_uid, 0)}</b>",
            parse_mode='HTML'
        )
    except Exception:
        pass

# --- Auto Install ---
TELEGRAM_MODULES = {
    'telebot': 'pyTelegramBotAPI', 'telegram': 'python-telegram-bot',
    'aiogram': 'aiogram', 'pyrogram': 'pyrogram', 'telethon': 'telethon',
    'requests': 'requests', 'bs4': 'beautifulsoup4', 'pillow': 'Pillow',
    'cv2': 'opencv-python', 'yaml': 'PyYAML', 'dotenv': 'python-dotenv',
    'pandas': 'pandas', 'numpy': 'numpy', 'flask': 'Flask',
    'psutil': 'psutil', 'uuid': None, 'asyncio': None, 'json': None,
    'datetime': None, 'os': None, 'sys': None, 're': None, 'time': None,
    'math': None, 'random': None, 'logging': None, 'threading': None,
    'subprocess': None, 'zipfile': None, 'tempfile': None, 'shutil': None,
    'sqlite3': None, 'atexit': None
}

def attempt_install_pip(mod, msg):
    pkg = TELEGRAM_MODULES.get(mod.lower(), mod)
    if pkg is None: return False
    try:
        bot.reply_to(msg, f"🐍 `{pkg}` ইনস্টল করা হচ্ছে...", parse_mode='Markdown')
        r = subprocess.run([sys.executable, '-m', 'pip', 'install', pkg],
                           capture_output=True, text=True, check=False,
                           encoding='utf-8', errors='ignore')
        if r.returncode == 0:
            bot.reply_to(msg, f"{PEM['ok']} `{pkg}` সফলভাবে ইনস্টল হয়েছে।", parse_mode='HTML')
            return True
        else:
            err = f"{PEM['no']} ইনস্টল ব্যর্থ হয়েছে।\n<pre>{r.stderr or r.stdout}</pre>"
            if len(err) > 4000: err = err[:4000] + "\n..."
            bot.reply_to(msg, err, parse_mode='HTML')
            return False
    except Exception as e:
        bot.reply_to(msg, f"{PEM['no']} সমস্যা হয়েছে: {e}", parse_mode='HTML')
        return False

def attempt_install_npm(mod, folder, msg):
    try:
        bot.reply_to(msg, f"🟠 npm `{mod}` ইনস্টল করা হচ্ছে...")
        r = subprocess.run(['npm', 'install', mod], capture_output=True, text=True,
                           check=False, cwd=folder, encoding='utf-8', errors='ignore')
        if r.returncode == 0:
            bot.reply_to(msg, f"{PEM['ok']} npm `{mod}` ইনস্টল হয়েছে।", parse_mode='HTML')
            return True
        else:
            err = f"{PEM['no']} npm ইনস্টল ব্যর্থ হয়েছে।\n<pre>{r.stderr or r.stdout}</pre>"
            if len(err) > 4000: err = err[:4000] + "\n..."
            bot.reply_to(msg, err, parse_mode='HTML')
            return False
    except FileNotFoundError:
        bot.reply_to(msg, f"{PEM['no']} 'npm' পাওয়া যায়নি।", parse_mode='HTML')
        return False
    except Exception as e:
        bot.reply_to(msg, f"{PEM['no']} সমস্যা হয়েছে: {e}", parse_mode='HTML')
        return False

# --- Run Scripts ---
def run_script(path, owner, folder, fn, msg_obj, attempt=1):
    max_attempts = 2
    if attempt > max_attempts:
        bot.reply_to(msg_obj, f"{PEM['no']} {max_attempts} বার চেষ্টার পরও চালু করা যায়নি।", parse_mode='HTML')
        return
    key = f"{owner}_{fn}"
    try:
        if not os.path.exists(path):
            bot.reply_to(msg_obj, f"{PEM['no']} স্ক্রিপ্ট ফাইল পাওয়া যায়নি।", parse_mode='HTML')
            if owner in user_files:
                user_files[owner] = [f for f in user_files.get(owner, []) if f[0] != fn]
            remove_user_file_db(owner, fn)
            return
        if attempt == 1:
            cp = None
            try:
                cp = subprocess.Popen([sys.executable, path], cwd=folder,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                      text=True, encoding='utf-8', errors='ignore')
                out, err = cp.communicate(timeout=5)
                rc = cp.returncode
                if rc != 0 and err:
                    m = re.search(r"ModuleNotFoundError: No module named '(.+?)'", err)
                    if m:
                        mod = m.group(1).strip().strip("'\"")
                        if attempt_install_pip(mod, msg_obj):
                            bot.reply_to(msg_obj, f"{PEM['wait']} আবার চেষ্টা করা হচ্ছে...", parse_mode='HTML')
                            time.sleep(2)
                            threading.Thread(target=run_script, args=(path, owner, folder, fn, msg_obj, attempt+1)).start()
                            return
                        return
                    else:
                        bot.reply_to(msg_obj, f"{PEM['no']} এরর:\n<pre>{err[:500]}</pre>", parse_mode='HTML')
                        return
            except subprocess.TimeoutExpired:
                if cp and cp.poll() is None: cp.kill(); cp.communicate()
            except FileNotFoundError:
                bot.reply_to(msg_obj, f"{PEM['no']} Python পাওয়া যায়নি।", parse_mode='HTML'); return
            except Exception as e:
                bot.reply_to(msg_obj, f"{PEM['no']} এরর: {e}", parse_mode='HTML'); return
            finally:
                if cp and cp.poll() is None: cp.kill(); cp.communicate()
        log_path = os.path.join(folder, f"{os.path.splitext(fn)[0]}.log")
        lf = None; pr = None
        try: lf = open(log_path, 'w', encoding='utf-8', errors='ignore')
        except Exception as e:
            bot.reply_to(msg_obj, f"{PEM['no']} লগ ফাইল খোলা যায়নি: {e}", parse_mode='HTML'); return
        try:
            si = None; cf = 0
            if os.name == 'nt':
                si = subprocess.STARTUPINFO(); si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                si.wShowWindow = subprocess.SW_HIDE
            pr = subprocess.Popen([sys.executable, path], cwd=folder,
                                  stdout=lf, stderr=lf, stdin=subprocess.PIPE,
                                  startupinfo=si, creationflags=cf,
                                  encoding='utf-8', errors='ignore')
            bot_scripts[key] = {
                'process': pr, 'log_file': lf, 'file_name': fn,
                'chat_id': msg_obj.chat.id, 'script_owner_id': owner,
                'start_time': datetime.now(), 'user_folder': folder,
                'type': 'py', 'script_key': key
            }
            bot.reply_to(msg_obj, f"{PEM['ok']} Python স্ক্রিপ্ট '{fn}' চালু হয়েছে! (PID: {pr.pid})", parse_mode='HTML')
        except FileNotFoundError:
            if lf and not lf.closed: lf.close()
            bot.reply_to(msg_obj, f"{PEM['no']} Python পাওয়া যায়নি।", parse_mode='HTML')
            bot_scripts.pop(key, None)
        except Exception as e:
            if lf and not lf.closed: lf.close()
            bot.reply_to(msg_obj, f"{PEM['no']} এরর: {e}", parse_mode='HTML')
            if pr and pr.poll() is None:
                kill_process_tree({'process': pr, 'log_file': lf, 'script_key': key})
            bot_scripts.pop(key, None)
    except Exception as e:
        bot.reply_to(msg_obj, f"{PEM['no']} এরর: {e}", parse_mode='HTML')
        if key in bot_scripts:
            kill_process_tree(bot_scripts[key]); del bot_scripts[key]

def run_js_script(path, owner, folder, fn, msg_obj, attempt=1):
    max_attempts = 2
    if attempt > max_attempts:
        bot.reply_to(msg_obj, f"{PEM['no']} {max_attempts} বার চেষ্টার পরও চালু করা যায়নি।", parse_mode='HTML')
        return
    key = f"{owner}_{fn}"
    try:
        if not os.path.exists(path):
            bot.reply_to(msg_obj, f"{PEM['no']} স্ক্রিপ্ট ফাইল পাওয়া যায়নি।", parse_mode='HTML')
            if owner in user_files:
                user_files[owner] = [f for f in user_files.get(owner, []) if f[0] != fn]
            remove_user_file_db(owner, fn)
            return
        if attempt == 1:
            cp = None
            try:
                cp = subprocess.Popen(['node', path], cwd=folder,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                      text=True, encoding='utf-8', errors='ignore')
                out, err = cp.communicate(timeout=5)
                rc = cp.returncode
                if rc != 0 and err:
                    m = re.search(r"Cannot find module '(.+?)'", err)
                    if m:
                        mod = m.group(1).strip().strip("'\"")
                        if not mod.startswith('.') and not mod.startswith('/'):
                            if attempt_install_npm(mod, folder, msg_obj):
                                bot.reply_to(msg_obj, f"{PEM['wait']} আবার চেষ্টা করা হচ্ছে...", parse_mode='HTML')
                                time.sleep(2)
                                threading.Thread(target=run_js_script, args=(path, owner, folder, fn, msg_obj, attempt+1)).start()
                                return
                            return
                    bot.reply_to(msg_obj, f"{PEM['no']} এরর:\n<pre>{err[:500]}</pre>", parse_mode='HTML')
                    return
            except subprocess.TimeoutExpired:
                if cp and cp.poll() is None: cp.kill(); cp.communicate()
            except FileNotFoundError:
                bot.reply_to(msg_obj, f"{PEM['no']} 'node' পাওয়া যায়নি।", parse_mode='HTML'); return
            except Exception as e:
                bot.reply_to(msg_obj, f"{PEM['no']} এরর: {e}", parse_mode='HTML'); return
            finally:
                if cp and cp.poll() is None: cp.kill(); cp.communicate()
        log_path = os.path.join(folder, f"{os.path.splitext(fn)[0]}.log")
        lf = None; pr = None
        try: lf = open(log_path, 'w', encoding='utf-8', errors='ignore')
        except Exception as e:
            bot.reply_to(msg_obj, f"{PEM['no']} লগ ফাইল সমস্যা: {e}", parse_mode='HTML'); return
        try:
            si = None; cf = 0
            if os.name == 'nt':
                si = subprocess.STARTUPINFO(); si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                si.wShowWindow = subprocess.SW_HIDE
            pr = subprocess.Popen(['node', path], cwd=folder,
                                  stdout=lf, stderr=lf, stdin=subprocess.PIPE,
                                  startupinfo=si, creationflags=cf,
                                  encoding='utf-8', errors='ignore')
            bot_scripts[key] = {
                'process': pr, 'log_file': lf, 'file_name': fn,
                'chat_id': msg_obj.chat.id, 'script_owner_id': owner,
                'start_time': datetime.now(), 'user_folder': folder,
                'type': 'js', 'script_key': key
            }
            bot.reply_to(msg_obj, f"{PEM['ok']} JS স্ক্রিপ্ট '{fn}' চালু হয়েছে! (PID: {pr.pid})", parse_mode='HTML')
        except FileNotFoundError:
            if lf and not lf.closed: lf.close()
            bot.reply_to(msg_obj, f"{PEM['no']} 'node' পাওয়া যায়নি।", parse_mode='HTML')
            bot_scripts.pop(key, None)
        except Exception as e:
            if lf and not lf.closed: lf.close()
            bot.reply_to(msg_obj, f"{PEM['no']} এরর: {e}", parse_mode='HTML')
            if pr and pr.poll() is None:
                kill_process_tree({'process': pr, 'log_file': lf, 'script_key': key})
            bot_scripts.pop(key, None)
    except Exception as e:
        bot.reply_to(msg_obj, f"{PEM['no']} এরর: {e}", parse_mode='HTML')
        if key in bot_scripts:
            kill_process_tree(bot_scripts[key]); del bot_scripts[key]

def restart_script_thread(owner, fn, msg_obj):
    stop_script_if_running(owner, fn)
    time.sleep(0.5)
    folder = get_user_folder(owner)
    fp = os.path.join(folder, fn)
    ft = next((f[1] for f in user_files.get(owner, []) if f[0] == fn), 'py')
    if not os.path.exists(fp):
        raw_send(msg_obj.chat.id, f"{PEM['no']} ফাইল পাওয়া যায়নি: <code>{fn}</code>", reply_keyboard=get_main_kb(msg_obj.from_user.id))
        return
    if ft == 'py':
        run_script(fp, owner, folder, fn, msg_obj)
    elif ft == 'js':
        run_js_script(fp, owner, folder, fn, msg_obj)

# --- DB Ops ---
DB_LOCK = threading.Lock()

def save_user_file(uid, fn, ft='py'):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute('INSERT OR REPLACE INTO user_files (user_id, file_name, file_type) VALUES (?, ?, ?)', (uid, fn, ft))
            conn.commit()
            if uid not in user_files: user_files[uid] = []
            user_files[uid] = [(n, t) for n, t in user_files[uid] if n != fn]
            user_files[uid].append((fn, ft))
        except Exception as e: logger.error(f"save_user_file: {e}")
        finally: conn.close()
    sync_user_to_firebase(uid)

def remove_user_file_db(uid, fn):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute('DELETE FROM user_files WHERE user_id = ? AND file_name = ?', (uid, fn))
            conn.commit()
            if uid in user_files:
                user_files[uid] = [f for f in user_files[uid] if f[0] != fn]
                if not user_files[uid]: del user_files[uid]
        except Exception as e: logger.error(f"remove_user_file: {e}")
        finally: conn.close()
    sync_user_to_firebase(uid)

def delete_hosted_file_completely(owner_id, fn):
    """Stop process if running, remove from pending approvals, remove disk file & log, remove from DB and Firebase."""
    stop_script_if_running(owner_id, fn)
    cleanup_pending_for_file(owner_id, fn)
    folder = get_user_folder(owner_id)
    fp = os.path.join(folder, fn)
    lp = os.path.join(folder, f"{os.path.splitext(fn)[0]}.log")
    if os.path.exists(fp):
        os.remove(fp)
    if os.path.exists(lp):
        os.remove(lp)
    remove_user_file_db(owner_id, fn)

def ban_user_db(uid, reason="অ্যাডমিন কর্তৃক ব্যানকৃত"):
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute('INSERT OR REPLACE INTO banned_users (user_id, reason, banned_at) VALUES (?, ?, ?)',
                      (uid, reason, now_str))
            conn.commit()
            banned_users[uid] = {'reason': reason, 'banned_at': now_str}
        finally:
            conn.close()
    sync_user_to_firebase(uid)

def unban_user_db(uid):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            cur = c.execute('DELETE FROM banned_users WHERE user_id = ?', (uid,))
            conn.commit()
            banned_users.pop(uid, None)
            ok = cur.rowcount > 0
        finally:
            conn.close()
    if ok:
        sync_user_to_firebase(uid)
    return ok

def stop_user_running_scripts(uid):
    stopped = 0
    for k in list(bot_scripts.keys()):
        if k.startswith(f"{uid}_"):
            pi = bot_scripts.pop(k, None)
            if pi:
                kill_process_tree(pi)
                stopped += 1
    return stopped

def build_plans_and_referral_text():
    lines = [
        f"{PEM['money']} <b>সাবস্ক্রিপশন প্রাইজ ও রেফারেল কনফিগারেশন</b>\n",
        "<b>📅 সাবস্ক্রিপশন প্ল্যানসমূহ:</b>"
    ]
    for days, pts in sorted(subscription_plans.items()):
        lines.append(f"• <b>{days} দিন</b> — <code>{pts}</code> পয়েন্ট")
    lines.extend([
        "\n<b>🔗 রেফারেল সিস্টেম:</b>",
        f"• প্রতি সফল রেফারে বোনাস: <code>{referral_reward_points}</code> পয়েন্ট",
        f"• সর্বনিম্ন রিডিম পয়েন্ট: <code>{redeem_min_points}</code> পয়েন্ট",
        "\n<b>⚙️ অ্যাডমিন কমান্ড (প্রাইজ ও রেফারেল বদলাতে):</b>",
        "• <code>setprice DAYS POINTS</code> (যেমন: <code>setprice 30 100</code>)",
        "• <code>setref POINTS</code> (যেমন: <code>setref 15</code>)",
        "• <code>setredeem POINTS</code> (যেমন: <code>setredeem 40</code>)",
        "• <code>givepts USER_ID POINTS</code>"
    ])
    return "\n".join(lines)

def build_all_hosted_files_report():
    """Build formatted HTML report of all hosted files across all users for admin review."""
    entries = []
    for owner_id, files in sorted(user_files.items()):
        for fn, ft in sorted(files):
            folder = get_user_folder(owner_id)
            fp = os.path.join(folder, fn)
            exists = os.path.exists(fp)
            running = is_bot_running(owner_id, fn)
            status = "🟢 চালু আছে" if running else ("🔴 বন্ধ আছে" if exists else "⚠ ফাইল নেই")
            size_str = ""
            if exists:
                sz = os.path.getsize(fp)
                size_str = f" | {sz / 1024:.1f} KB" if sz >= 1024 else f" | {sz} B"
            entries.append((owner_id, fn, ft, status, size_str))

    if not entries:
        return f"{PEM['file']} <b>সব হোস্ট করা ফাইল</b>\n\nকোনো হোস্ট করা ফাইল পাওয়া যায়নি।"

    lines = [
        f"{PEM['admin']} <b>সব হোস্ট করা ফাইল ({len(entries)}টি)</b>\n",
        f"{PEM['pin']} ডিলিট কমান্ড: <code>deluserfile UID filename</code>\n"
    ]
    current_owner = None
    for owner_id, fn, ft, status, size_str in entries:
        if owner_id != current_owner:
            current_owner = owner_id
            lines.append(f"\n{PEM['user']} ইউজার ID: <code>{owner_id}</code>")
        lines.append(
            f"  • <code>{fn}</code> ({ft.upper()}{size_str}) — {status}\n"
            f"    ডিলিট: <code>deluserfile {owner_id} {fn}</code>"
        )
    return "\n".join(lines)

def build_pending_queue_report():
    if not pending_approvals:
        return f"{PEM['wait']} <b>অপেক্ষমাণ অ্যাপ্রুভাল তালিকা</b>\n\nবর্তমানে কোনো পেন্ডিং রিকোয়েস্ট নেই।"
    lines = [f"{PEM['wait']} <b>অপেক্ষমাণ অ্যাপ্রুভাল তালিকা ({len(pending_approvals)}টি)</b>\n"]
    for aid, ap in pending_approvals.items():
        uname = f"@{ap['username']}" if ap.get('username') else "নেই"
        lines.append(
            f"• ID: <code>{aid}</code> | ফাইল: <code>{ap['file_name']}</code> ({ap['file_type'].upper()})\n"
            f"  ইউজার: <code>{ap['user_id']}</code> ({uname})\n"
            f"  অ্যাকশন: <code>approve {aid}</code> / <code>reject {aid}</code>"
        )
    return "\n".join(lines)

def build_premium_list_report():
    now = datetime.now()
    active_subs = []
    for uid, info in sorted(user_subscriptions.items()):
        exp = info.get('expiry')
        if exp and exp > now:
            days_left = (exp - now).days
            active_subs.append((uid, exp.strftime("%Y-%m-%d"), days_left))
    if not active_subs:
        return f"{PEM['money']} <b>সক্রিয় প্রিমিয়াম সাবস্ক্রিপশন</b>\n\nবর্তমানে কোনো সক্রিয় প্রিমিয়াম ইউজার নেই।"
    lines = [f"{PEM['money']} <b>সক্রিয় প্রিমিয়াম ইউজার ({len(active_subs)}জন)</b>\n"]
    for uid, exp_s, dl in active_subs:
        lines.append(f"• <code>{uid}</code> — মেয়াদ শেষ: <b>{exp_s}</b> ({dl} দিন বাকি)")
    return "\n".join(lines)

def build_banned_users_report():
    if not banned_users:
        return f"⛔ <b>ব্যানকৃত ইউজার তালিকা</b>\n\nকোনো ব্যানকৃত ইউজার নেই।"
    lines = [f"⛔ <b>ব্যানকৃত ইউজার তালিকা ({len(banned_users)}জন)</b>\n"]
    for uid, info in sorted(banned_users.items()):
        lines.append(
            f"• <code>{uid}</code> — কারণ: {info.get('reason', 'নেই')}\n"
            f"  সময়: {info.get('banned_at', 'নেই')} | <code>unban {uid}</code>"
        )
    return "\n".join(lines)

def build_user_info_report(target_uid):
    now = datetime.now()
    is_adm = target_uid in admin_ids
    is_own = target_uid == OWNER_ID
    is_ban = target_uid in banned_users
    sub = user_subscriptions.get(target_uid)
    sub_str = "ফ্রি"
    if sub and sub.get('expiry') and sub['expiry'] > now:
        sub_str = f"প্রিমিয়াম (মেয়াদ শেষ: {sub['expiry']:%Y-%m-%d}, {(sub['expiry'] - now).days} দিন বাকি)"
    files = user_files.get(target_uid, [])
    running_cnt = sum(1 for fn, _ in files if is_bot_running(target_uid, fn))
    lines = [
        f"{PEM['user']} <b>ইউজার কন্ট্রোল তথ্য: <code>{target_uid}</code></b>\n",
        f"• ভূমিকা: {'ওনার' if is_own else ('অ্যাডমিন' if is_adm else 'ইউজার')}",
        f"• অবস্থা: {'⛔ ব্যানকৃত' if is_ban else '✅ সক্রিয়'}",
        f"• প্ল্যান: {sub_str}",
        f"• পয়েন্ট: <code>{user_points.get(target_uid, 0)}</code> | রেফার: <code>{referral_counts.get(target_uid, 0)}</code>",
        f"• ফাইল: {len(files)} / {get_user_file_limit(target_uid)} (চালু আছে: {running_cnt}টি)"
    ]
    if is_ban:
        lines.append(f"• ব্যানের কারণ: {banned_users[target_uid].get('reason', 'নেই')}")
    if files:
        lines.append("\n<b>হোস্ট করা ফাইলসমূহ:</b>")
        for fn, ft in files:
            st = "🟢" if is_bot_running(target_uid, fn) else "🔴"
            lines.append(f"  {st} <code>{fn}</code> ({ft.upper()}) — <code>deluserfile {target_uid} {fn}</code>")
    return "\n".join(lines)

def send_long_text(chat_id, text, reply_keyboard=None):
    if len(text) <= 3900:
        raw_send(chat_id, text, reply_keyboard=reply_keyboard)
        return
    for i in range(0, len(text), 3900):
        raw_send(chat_id, text[i:i+3900], reply_keyboard=reply_keyboard)

def add_active_user(uid):
    active_users.add(uid)
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute('INSERT OR IGNORE INTO active_users (user_id) VALUES (?)', (uid,))
            conn.commit()
        except Exception as e: logger.error(f"add_active_user: {e}")
        finally: conn.close()
    sync_user_to_firebase(uid)

def save_subscription(uid, exp):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute('INSERT OR REPLACE INTO subscriptions (user_id, expiry) VALUES (?, ?)', (uid, exp.isoformat()))
            conn.commit()
            user_subscriptions[uid] = {'expiry': exp}
        except Exception as e: logger.error(f"save_sub: {e}")
        finally: conn.close()
    sync_user_to_firebase(uid)

def remove_subscription_db(uid):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute('DELETE FROM subscriptions WHERE user_id = ?', (uid,))
            conn.commit()
            user_subscriptions.pop(uid, None)
        except Exception as e: logger.error(f"remove_sub: {e}")
        finally: conn.close()
    sync_user_to_firebase(uid)

def add_admin_db(uid):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute('INSERT OR IGNORE INTO admins (user_id) VALUES (?)', (uid,))
            conn.commit()
            admin_ids.add(uid)
        except Exception as e: logger.error(f"add_admin: {e}")
        finally: conn.close()
    sync_user_to_firebase(uid)

def remove_admin_db(uid):
    if uid == OWNER_ID: return False
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        removed = False
        try:
            c.execute('DELETE FROM admins WHERE user_id = ?', (uid,))
            conn.commit()
            removed = c.rowcount > 0
            if removed: admin_ids.discard(uid)
            return removed
        except Exception as e: logger.error(f"remove_admin: {e}"); return False
        finally: conn.close()

# --- Force Join Channels ---
def get_force_channels():
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        try:
            c = conn.cursor()
            c.execute('SELECT chat_id, title, invite_link FROM force_channels ORDER BY title')
            return c.fetchall()
        finally:
            conn.close()

def add_force_channel_db(chat_id, title, invite_link):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        try:
            conn.execute('INSERT OR REPLACE INTO force_channels (chat_id, title, invite_link) VALUES (?, ?, ?)',
                         (str(chat_id), title, invite_link))
            conn.commit()
        finally:
            conn.close()

def remove_force_channel_db(chat_id):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        try:
            cur = conn.execute('DELETE FROM force_channels WHERE chat_id = ?', (str(chat_id),))
            conn.commit()
            return cur.rowcount > 0
        finally:
            conn.close()

def user_joined_required_channels(uid):
    if uid in admin_ids:
        return True
    for chat_id, _, _ in get_force_channels():
        try:
            member = bot.get_chat_member(chat_id, uid)
            if member.status not in ('member', 'administrator', 'creator'):
                return False
        except Exception:
            return False
    return True

# --- Updated Force Join Prompt (Exactly like the image) ---
def send_force_join_prompt(chat_id, uid):
    channels = get_force_channels()
    if not channels:
        return False

    kb = []
    for _, title, link in channels:
        kb.append([rbtn(f"🔊 চ্যানেলে জয়েন করুন", "5352597830089347330", "primary")])

    kb.append([rbtn("✅ জয়েন করেছি", "6111726981760423576", "success")])

    text = (
        "⚠️ <b>বট ব্যবহার করতে হলে অবশ্যই আমাদের চ্যানেলে জয়েন থাকতে হবে!</b>\n\n"
        "দয়া করে নিচের লিংকে জয়েন করে <b>✅ জয়েন করেছি</b> বাটনে ক্লিক করুন।"
    )

    raw_send(chat_id, text, reply_keyboard=kb)
    return True

def process_add_channel(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    if m.text and m.text.lower() == '/cancel':
        raw_send(m.chat.id, "বাতিল করা হয়েছে।", reply_keyboard=get_main_kb(uid)); return
    value = (m.text or '').strip()
    try:
        if value.startswith('https://t.me/'):
            username = '@' + value.rstrip('/').split('/')[-1]
        elif value.startswith('@'):
            username = value
        else:
            username = value
        chat = bot.get_chat(username)
        chat_id = str(chat.id)
        title = getattr(chat, 'title', None) or getattr(chat, 'username', None) or chat_id
        link = getattr(chat, 'invite_link', None)
        if not link:
            un = getattr(chat, 'username', None)
            if un: link = f"https://t.me/{un}"
            else:
                try: link = bot.export_chat_invite_link(chat.id)
                except: link = None
        if not link:
            raw_send(m.chat.id, f"{PEM['no']} Invite link পাওয়া যায়নি। Bot-কে channel/group admin করে আবার try করুন।", reply_keyboard=get_main_kb(uid)); return
        me = bot.get_me()
        bot.get_chat_member(chat.id, me.id)
        add_force_channel_db(chat_id, title, link)
        raw_send(m.chat.id, f"{PEM['ok']} যোগ করা হয়েছে: <b>{title}</b>\n<code>{chat_id}</code>", reply_keyboard=get_admin_panel_kb())
    except Exception as e:
        raw_send(m.chat.id, f"{PEM['no']} Channel/group যোগ করা যায়নি। Bot-কে সেখানে admin করুন এবং @username/link দিন।\n<code>{str(e)[:500]}</code>", reply_keyboard=get_admin_panel_kb())

def host_request_text(status, aid, ap):
    username = ap.get("username")
    uname = f"@{username}" if username else "নেই"
    created = datetime.fromtimestamp(ap.get("timestamp", time.time())).strftime("%Y-%m-%d %H:%M:%S")
    filename = ap.get("file_name", "অজানা")
    user_id = ap.get("user_id", "নেই")
    if status == "pending":
        heading = "⚡ নতুন বট হোস্টিং রিকোয়েস্ট"
        status_line = "অবস্থা: পেন্ডিং 🎯"
    elif status == "approved":
        heading = "🎉 নতুন বট সফলভাবে হোস্ট করা হয়েছে ✓"
        status_line = "অবস্থা: সফল ✓"
    else:
        heading = "🚫 নতুন বট রিকোয়েস্ট বাতিল করা হয়েছে ✧"
        status_line = "অবস্থা: বাতিল ✧"
    return (
        f"{heading}\n\n"
        f"🤖 ফাইলের তথ্য\n\n"
        f"নাম: {filename}\n"
        f"অর্ডার ID: {aid}\n"
        f"সময়: {created}\n\n"
        f"👤 ক্লায়েন্ট তথ্য\n\n"
        f"ইউজারনেম: {uname}\n"
        f"ID: {user_id}\n\n"
        f"{status_line}\n\n"
        f"বট = @asfreehosting_bot"
    )

def publish_pending_host_request(aid, ap):
    markup = types.InlineKeyboardMarkup()
    markup.row(
        types.InlineKeyboardButton("✓ APPROVE", callback_data=f"hostapprove:{aid}"),
        types.InlineKeyboardButton("✧ CANCEL", callback_data=f"hostcancel:{aid}")
    )
    try:
        sent = bot.send_message(
            UPDATE_CHANNEL_CHAT, host_request_text("pending", aid, ap),
            reply_markup=markup, disable_web_page_preview=True
        )
        ap["channel_chat_id"] = sent.chat.id
        ap["channel_message_id"] = sent.message_id
    except Exception as e:
        logger.error(f"pending update-channel notice failed: {e}")

def update_host_request_post(aid, ap, status):
    chat_id = ap.get("channel_chat_id", UPDATE_CHANNEL_CHAT)
    message_id = ap.get("channel_message_id")
    if not message_id:
        return
    try:
        bot.edit_message_text(
            host_request_text(status, aid, ap), chat_id, message_id,
            reply_markup=None, disable_web_page_preview=True
        )
    except Exception as e:
        logger.error(f"update channel status edit failed: {e}")

# --- Notifications ---
def notify_admin_new_file(aid, uid, uname, fname, fn, ft, is_zip=False, file_path=None):
    txt = (
        f"{PEM['bell']} <b>নতুন ফাইল আপলোড — অ্যাপ্রুভাল প্রয়োজন!</b>\n\n"
        f"{PEM['user']} নাম: <b>{fname}</b>\n"
        f"{PEM['user']} ইউজারনেম: @{uname or 'নেই'}\n"
        f"{PEM['user']} ইউজার ID: <code>{uid}</code>\n\n"
        f"{PEM['file']} ফাইল: <code>{fn}</code>\n"
        f"{PEM['gear']} ধরন: <b>{ft.upper()}</b>"
        + (f"\n📦 (ZIP আর্কাইভ)" if is_zip else "") +
        f"\n\n{PEM['pin']} অ্যাপ্রুভাল ID: <code>{aid}</code>\n\n"
        f"{PEM['wait']} চালু করতে Approve করুন, অথবা মুছে ফেলতে Reject করুন।\n\n"
        f"👉 পাঠান: <code>approve {aid}</code> অথবা <code>reject {aid}</code>"
    )
    for admin in set([int(ADMIN_ID)] + list(admin_ids)):
        try:
            raw_send(admin, txt)
            if file_path and os.path.exists(file_path):
                with open(file_path, 'rb') as f:
                    bot.send_document(admin, f, caption=f"📁 কোড ফাইল — অ্যাপ্রুভাল ID: {aid}")
        except Exception as e:
            logger.error(f"notify admin {admin}: {e}")

def notify_user_approved(uid, fn, ft):
    try:
        txt = (f"{PEM['ok']} <b>ফাইল অ্যাপ্রুভ ও চালু হয়েছে!</b>\n\n"
               f"{PEM['file']} ফাইল: <code>{fn}</code>\n"
               f"{PEM['gear']} ধরন: {ft.upper()}\n\n"
               f"{PEM['rocket']} আপনার ফাইল এখন চলছে!")
        raw_send(uid, txt, reply_keyboard=get_main_kb(uid))
    except Exception as e: logger.error(f"notify_user_approved: {e}")

def notify_user_rejected(uid, fn, reason=""):
    try:
        txt = (f"{PEM['no']} <b>ফাইল রিজেক্ট করা হয়েছে!</b>\n\n"
               f"{PEM['file']} ফাইল: <code>{fn}</code>\n\n")
        if reason: txt += f"{PEM['msg']} কারণ: {reason}\n\n"
        txt += f"{PEM['wait']} প্রয়োজনে সাপোর্টে যোগাযোগ করুন।"
        raw_send(uid, txt, reply_keyboard=get_main_kb(uid))
    except Exception as e: logger.error(f"notify_user_rejected: {e}")

# --- File Handling ---
def handle_zip(content, zname, message):
    uid = message.from_user.id
    folder = get_user_folder(uid)
    tdir = None
    try:
        tdir = tempfile.mkdtemp(prefix=f"u_{uid}_zip_")
        zp = os.path.join(tdir, zname)
        with open(zp, 'wb') as f: f.write(content)
        with zipfile.ZipFile(zp, 'r') as z:
            for m in z.infolist():
                mp = os.path.abspath(os.path.join(tdir, m.filename))
                if not mp.startswith(os.path.abspath(tdir)):
                    raise zipfile.BadZipFile(f"অনিরাপদ পাথ: {m.filename}")
            z.extractall(tdir)
        items = os.listdir(tdir)
        py_f = [f for f in items if f.endswith('.py')]
        js_f = [f for f in items if f.endswith('.js')]
        req = 'requirements.txt' if 'requirements.txt' in items else None
        pkg = 'package.json' if 'package.json' in items else None

        main_s = None; ft = None
        for p in ['main.py', 'bot.py', 'app.py']:
            if p in py_f: main_s = p; ft = 'py'; break
        if not main_s:
            for p in ['index.js', 'main.js', 'bot.js', 'app.js']:
                if p in js_f: main_s = p; ft = 'js'; break
        if not main_s:
            if py_f: main_s = py_f[0]; ft = 'py'
            elif js_f: main_s = js_f[0]; ft = 'js'
        if not main_s:
            bot.reply_to(message, f"{PEM['no']} কোনো .py বা .js ফাইল পাওয়া যায়নি!", parse_mode='HTML'); return

        threats = scan_file_for_threats(os.path.join(tdir, main_s), extra_dir=tdir)
        if threats and uid not in admin_ids:
            auto_reject_malicious_upload(uid, message.from_user.username, message.from_user.first_name,
                                         main_s, ft, os.path.join(tdir, main_s), threats, message)
            return

        if req:
            rp = os.path.join(tdir, req)
            bot.reply_to(message, f"{PEM['wait']} Python ডিপেন্ডেন্সি ইনস্টল হচ্ছে...", parse_mode='HTML')
            try:
                subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', rp],
                               capture_output=True, text=True, check=True,
                               encoding='utf-8', errors='ignore')
                bot.reply_to(message, f"{PEM['ok']} Python ডিপেন্ডেন্সি ইনস্টল হয়েছে।", parse_mode='HTML')
            except subprocess.CalledProcessError as e:
                err = f"{PEM['no']} ইনস্টল ব্যর্থ হয়েছে।\n<pre>{e.stderr or e.stdout}</pre>"
                if len(err) > 4000: err = err[:4000] + "\n..."
                bot.reply_to(message, err, parse_mode='HTML'); return
        if pkg:
            bot.reply_to(message, f"{PEM['wait']} Node ডিপেন্ডেন্সি ইনস্টল হচ্ছে...", parse_mode='HTML')
            try:
                subprocess.run(['npm', 'install'], capture_output=True, text=True,
                               check=True, cwd=tdir, encoding='utf-8', errors='ignore')
                bot.reply_to(message, f"{PEM['ok']} Node ডিপেন্ডেন্সি ইনস্টল হয়েছে।", parse_mode='HTML')
            except FileNotFoundError:
                bot.reply_to(message, f"{PEM['no']} 'npm' পাওয়া যায়নি।", parse_mode='HTML'); return
            except subprocess.CalledProcessError as e:
                err = f"{PEM['no']} ইনস্টল ব্যর্থ হয়েছে।\n<pre>{e.stderr or e.stdout}</pre>"
                if len(err) > 4000: err = err[:4000] + "\n..."
                bot.reply_to(message, err, parse_mode='HTML'); return

        for name in os.listdir(tdir):
            src = os.path.join(tdir, name)
            dst = os.path.join(folder, name)
            if os.path.isdir(dst): shutil.rmtree(dst)
            elif os.path.exists(dst): os.remove(dst)
            shutil.move(src, dst)
        stop_script_if_running(uid, main_s)
        save_user_file(uid, main_s, ft)
        aid = str(uuid.uuid4())[:8].upper()
        pending_approvals[aid] = {
            'user_id': uid, 'file_name': main_s, 'file_type': ft,
            'file_path': os.path.join(folder, main_s),
            'user_folder': folder, 'message_info': message,
            'is_zip': True, 'main_script': main_s, 'timestamp': time.time(),
            'username': message.from_user.username
        }
        publish_pending_host_request(aid, pending_approvals[aid])
        txt = (f"{PEM['ok']} <b>ফাইল এক্সট্র্যাক্ট ও ডিপেন্ডেন্সি ইনস্টল সম্পন্ন!</b>\n\n"
               f"{PEM['wait']} <b>অ্যাডমিন অ্যাপ্রুভাল</b>-এর অপেক্ষায় আছে।\n"
               f"{PEM['pin']} অ্যাপ্রুভাল ID: <code>{aid}</code>\n\n"
               f"অ্যাপ্রুভ হলে আপনাকে জানানো হবে।")
        raw_send(uid, txt, reply_keyboard=get_main_kb(uid))
        notify_admin_new_file(aid, uid, message.from_user.username,
                              message.from_user.first_name, main_s, ft, is_zip=True, file_path=os.path.join(folder, main_s))
    except zipfile.BadZipFile as e:
        bot.reply_to(message, f"{PEM['no']} অবৈধ ZIP ফাইল: {e}", parse_mode='HTML')
    except Exception as e:
        logger.error(f"zip err: {e}", exc_info=True)
        bot.reply_to(message, f"{PEM['no']} এরর: {e}", parse_mode='HTML')
    finally:
        if tdir and os.path.exists(tdir):
            try: shutil.rmtree(tdir)
            except: pass

def handle_js(path, uid, folder, fn, message):
    try:
        threats = scan_file_for_threats(path)
        if threats and uid not in admin_ids:
            auto_reject_malicious_upload(uid, message.from_user.username, message.from_user.first_name,
                                         fn, 'js', path, threats, message)
            return
        stop_script_if_running(uid, fn)
        save_user_file(uid, fn, 'js')
        aid = str(uuid.uuid4())[:8].upper()
        pending_approvals[aid] = {
            'user_id': uid, 'file_name': fn, 'file_type': 'js',
            'file_path': path, 'user_folder': folder,
            'message_info': message, 'is_zip': False,
            'main_script': fn, 'timestamp': time.time(),
            'username': message.from_user.username
        }
        publish_pending_host_request(aid, pending_approvals[aid])
        txt = (f"{PEM['ok']} <b>JS ফাইল গ্রহণ করা হয়েছে!</b>\n\n"
               f"{PEM['wait']} <b>অ্যাডমিন অ্যাপ্রুভাল</b>-এর অপেক্ষায় আছে।\n"
               f"{PEM['pin']} অ্যাপ্রুভাল ID: <code>{aid}</code>")
        raw_send(uid, txt, reply_keyboard=get_main_kb(uid))
        notify_admin_new_file(aid, uid, message.from_user.username,
                              message.from_user.first_name, fn, 'js', is_zip=False, file_path=path)
    except Exception as e:
        logger.error(f"js err: {e}", exc_info=True)
        bot.reply_to(message, f"{PEM['no']} এরর: {e}", parse_mode='HTML')

def handle_py(path, uid, folder, fn, message):
    try:
        threats = scan_file_for_threats(path)
        if threats and uid not in admin_ids:
            auto_reject_malicious_upload(uid, message.from_user.username, message.from_user.first_name,
                                         fn, 'py', path, threats, message)
            return
        stop_script_if_running(uid, fn)
        save_user_file(uid, fn, 'py')
        aid = str(uuid.uuid4())[:8].upper()
        pending_approvals[aid] = {
            'user_id': uid, 'file_name': fn, 'file_type': 'py',
            'file_path': path, 'user_folder': folder,
            'message_info': message, 'is_zip': False,
            'main_script': fn, 'timestamp': time.time(),
            'username': message.from_user.username
        }
        publish_pending_host_request(aid, pending_approvals[aid])
        txt = (f"{PEM['ok']} <b>Python ফাইল গ্রহণ করা হয়েছে!</b>\n\n"
               f"{PEM['wait']} <b>অ্যাডমিন অ্যাপ্রুভাল</b>-এর অপেক্ষায় আছে।\n"
               f"{PEM['pin']} অ্যাপ্রুভাল ID: <code>{aid}</code>")
        raw_send(uid, txt, reply_keyboard=get_main_kb(uid))
        notify_admin_new_file(aid, uid, message.from_user.username,
                              message.from_user.first_name, fn, 'py', is_zip=False, file_path=path)
    except Exception as e:
        logger.error(f"py err: {e}", exc_info=True)
        bot.reply_to(message, f"{PEM['no']} এরর: {e}", parse_mode='HTML')

# --- Welcome ---
def send_welcome(chat_id, user_id, first_name, username, start_payload=None):
    global bot_locked
    if is_user_banned(user_id):
        rsn = banned_users.get(user_id, {}).get('reason', 'অ্যাডমিন কর্তৃক ব্যানকৃত')
        raw_send(chat_id, f"⛔ <b>আপনি এই বট ব্যবহারে ব্যানকৃত!</b>\nকারণ: {rsn}")
        return
    if bot_locked and user_id not in admin_ids:
        raw_send(chat_id, f"{PEM['warn']} অ্যাডমিন বটটি লক করে রেখেছেন।", reply_keyboard=get_main_kb(user_id))
        return
    if user_id not in admin_ids and not user_joined_required_channels(user_id):
        if start_payload:
            context_ref_cache[user_id] = start_payload
        send_force_join_prompt(chat_id, user_id)
        return
    if user_id not in active_users:
        add_active_user(user_id)
        payload_to_use = start_payload or context_ref_cache.pop(user_id, None)
        process_referral_bonus(user_id, payload_to_use)
        try:
            bot.send_message(OWNER_ID,
                f"🎉 নতুন ইউজার!\n👤 {first_name}\n✳️ @{username or 'নেই'}\n🆔 <code>{user_id}</code>",
                parse_mode='HTML')
        except: pass
    limit = get_user_file_limit(user_id)
    curr = get_user_file_count(user_id)
    lim_str = str(limit) if limit != float('inf') else "আনলিমিটেড"
    exp_info = ""
    if user_id == OWNER_ID: st = f"{PEM['crown']} ওনার"
    elif user_id in admin_ids: st = f"{PEM['admin']} অ্যাডমিন"
    elif user_id in user_subscriptions:
        e = user_subscriptions[user_id].get('expiry')
        if e and e > datetime.now():
            st = f"{PEM['check']} প্রিমিয়াম"; dl = (e - datetime.now()).days
            exp_info = f"\n{PEM['wait']} মেয়াদ শেষ হবে {dl} দিন পর"
        else: st = f"{PEM['user']} ফ্রি (মেয়াদ শেষ)"; remove_subscription_db(user_id)
    else: st = f"{PEM['user']} ফ্রি ইউজার"
    txt = (f"{PEM['hi']} <b>স্বাগতম, {first_name}!</b>\n\n"
           f"{PEM['user']} ID: <code>{user_id}</code>\n"
           f"✳️ ইউজারনেম: @{username or 'সেট করা নেই'}\n"
           f"🔰 স্ট্যাটাস: {st}{exp_info}\n"
           f"{PEM['money']} পয়েন্ট: <code>{user_points.get(user_id, 0)}</code> | রেফার: <code>{referral_counts.get(user_id, 0)}</code>\n"
           f"{PEM['file']} ফাইল: {curr} / {lim_str}\n\n"
           f"{PEM['gear']} Python (`.py`) বা JS (`.js`) স্ক্রিপ্ট হোস্ট ও রান করুন।\n"
           f"{PEM['warn']} সব ফাইল অটো-স্ক্যান হয় এবং চালানোর আগে <b>অ্যাডমিন অ্যাপ্রুভাল</b> লাগে।\n\n"
           f"{PEM['pin']} নিচের বাটনগুলো ব্যবহার করুন।")
    raw_send(chat_id, txt, reply_keyboard=get_main_kb(user_id))

context_ref_cache = {}

# --- Commands ---
@bot.message_handler(commands=['start', 'help'])
def cmd_start(m):
    parts = (m.text or "").split(maxsplit=1)
    payload = parts[1].strip() if len(parts) == 2 else None
    send_welcome(m.chat.id, m.from_user.id, m.from_user.first_name, m.from_user.username, start_payload=payload)

@bot.message_handler(commands=['admin'])
def cmd_admin(m):
    if m.from_user.id in admin_ids:
        raw_send(m.chat.id, f"{PEM['admin']} <b>অ্যাডমিন প্যানেল</b>\n{PEM['pin']} নিচের বাটনগুলো ব্যবহার করুন।",
                 reply_keyboard=get_admin_panel_kb())
    else:
        bot.reply_to(m, f"{PEM['no']} আপনি অ্যাডমিন নন।", parse_mode='HTML')

# --- Approve / Reject via text command ---
def decide_host_request(aid, action, actor_id, reply_message=None):
    if actor_id not in admin_ids:
        if reply_message:
            bot.reply_to(reply_message, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", parse_mode='HTML')
        return False
    ap = pending_approvals.get(aid)
    if not ap:
        if reply_message:
            bot.reply_to(reply_message, f"{PEM['no']} রিকোয়েস্ট পাওয়া যায়নি বা ইতিমধ্যে প্রসেস করা হয়েছে।", parse_mode='HTML')
        return False

    file_uid = ap['user_id']
    fn = ap['file_name']
    ft = ap['file_type']
    fp = ap['file_path']
    folder = ap['user_folder']
    om = ap.get('message_info')

    pending_approvals.pop(aid, None)
    if action == "approve":
        try:
            stop_script_if_running(file_uid, fn)
            target = om if om else reply_message
            if ft == 'py':
                threading.Thread(target=run_script, args=(fp, file_uid, folder, fn, target)).start()
            elif ft == 'js':
                threading.Thread(target=run_js_script, args=(fp, file_uid, folder, fn, target)).start()
            notify_user_approved(file_uid, fn, ft)
            update_host_request_post(aid, ap, "approved")
            if reply_message:
                bot.reply_to(reply_message,
                    f"{PEM['ok']} <b>অ্যাপ্রুভ ও চালু করা হয়েছে!</b>\n\n"
                    f"{PEM['user']} ইউজার: <code>{file_uid}</code>\n"
                    f"{PEM['file']} ফাইল: <code>{fn}</code>",
                    parse_mode='HTML')
            return True
        except Exception as e:
            logger.error(f"approve err: {e}", exc_info=True)
            if reply_message:
                bot.reply_to(reply_message, f"{PEM['no']} এরর: {e}", parse_mode='HTML')
            return False

    # Reject: ensure process is stopped and file/record is completely removed so it never keeps running
    stop_script_if_running(file_uid, fn)
    try:
        if fp and os.path.exists(fp):
            os.remove(fp)
        lp = os.path.join(folder, f"{os.path.splitext(fn)[0]}.log")
        if os.path.exists(lp):
            os.remove(lp)
        remove_user_file_db(file_uid, fn)
    except Exception as e:
        logger.error(f"reject del: {e}")
    notify_user_rejected(file_uid, fn, reason="অ্যাডমিন হোস্টিং রিকোয়েস্ট বাতিল করেছেন।")
    update_host_request_post(aid, ap, "canceled")
    if reply_message:
        bot.reply_to(reply_message,
            f"{PEM['no']} <b>বাতিল ও মুছে ফেলা হয়েছে!</b>\n\n"
            f"{PEM['user']} ইউজার: <code>{file_uid}</code>\n"
            f"{PEM['file']} ফাইল: <code>{fn}</code>",
            parse_mode='HTML')
    return True


@bot.message_handler(func=lambda m: m.text and (m.text.lower().startswith("approve ") or m.text.lower().startswith("reject ")))
def handle_approval_text(m):
    uid = m.from_user.id
    if uid not in admin_ids:
        bot.reply_to(m, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", parse_mode='HTML')
        return
    parts = m.text.strip().split()
    if len(parts) != 2:
        bot.reply_to(m, f"{PEM['warn']} ব্যবহার করুন: <code>approve ABCD1234</code> অথবা <code>reject ABCD1234</code>", parse_mode='HTML')
        return
    action = "approve" if parts[0].lower() == "approve" else "cancel"
    decide_host_request(parts[1].upper(), action, uid, m)


@bot.callback_query_handler(func=lambda call: call.data and call.data.startswith(("hostapprove:", "hostcancel:")))
def handle_host_request_callback(call):
    uid = call.from_user.id
    if uid not in admin_ids:
        bot.answer_callback_query(call.id, "শুধুমাত্র অ্যাডমিনরা এটি করতে পারবেন।", show_alert=True)
        return
    prefix, aid = call.data.split(":", 1)
    action = "approve" if prefix == "hostapprove" else "cancel"
    ok = decide_host_request(aid.upper(), action, uid)
    try:
        bot.answer_callback_query(call.id, "রিকোয়েস্ট আপডেট হয়েছে।" if ok else "রিকোয়েস্ট ইতিমধ্যে প্রসেস হয়েছে বা পাওয়া যায়নি।")
    except Exception:
        pass


# --- Button Text Handler ---
@bot.message_handler(func=lambda m: m.text in [
    "⌁ Updates Channel", "⎘ Upload File", "⎅ Check Files",
    "⍞ Bot Speed", "⏧ Contact Owner", "⎔ Statistics",
    "⏍ Subscriptions", "◈ Broadcast", "✧ Lock Bot",
    "🟢 Running All Code", "♛ Admin Panel", "🟢 Run All",
    "⎙ All Hosted Files", "⏳ Pending Queue", "⏍ Premium List",
    "⛔ Banned Users", "🛑 Stop All Running", "🧹 Clean Missing",
    "⊕ ADD CHANNEL", "⊖ REMOVE CHANNEL",
    "✅ জয়েন করেছি", "🔙 Back", "⏍ My Account", "⎙ Info & FAQs",
    "🔊 চ্যানেলে জয়েন করুন",
    "🔗 My Referral", "⍟ Redeem / Plans", "💎 Price & Referral", "🔗 Ref Config"
])
def handle_btn(m):
    global bot_locked
    t = m.text; uid = m.from_user.id

    if is_user_banned(uid):
        rsn = banned_users.get(uid, {}).get('reason', 'অ্যাডমিন কর্তৃক ব্যানকৃত')
        raw_send(m.chat.id, f"⛔ <b>আপনি এই বট ব্যবহারে ব্যানকৃত!</b>\nকারণ: {rsn}")
        return

    if t == "✅ জয়েন করেছি":
        if user_joined_required_channels(uid):
            send_welcome(m.chat.id, uid, m.from_user.first_name, m.from_user.username)
        else:
            send_force_join_prompt(m.chat.id, uid)
        return
    if uid not in admin_ids and not user_joined_required_channels(uid):
        send_force_join_prompt(m.chat.id, uid)
        return

    if t == "⌁ Updates Channel":
        raw_send(m.chat.id, f"{PEM['msg']} <b>আপডেট চ্যানেল:</b>\n{UPDATE_CHANNEL}",
                 reply_keyboard=get_main_kb(uid))
    elif t == "🔗 My Referral":
        me_bot = bot.get_me()
        ref_link = f"https://t.me/{me_bot.username}?start=ref_{uid}"
        pts = user_points.get(uid, 0)
        rcnt = referral_counts.get(uid, 0)
        raw_send(
            m.chat.id,
            f"🔗 <b>আপনার রেফারেল প্যানেল</b>\n\n"
            f"• আপনার রেফারেল লিংক:\n<code>{ref_link}</code>\n\n"
            f"• মোট রেফার: <b>{rcnt}</b> জন\n"
            f"• বর্তমান পয়েন্ট: <b>{pts}</b>\n"
            f"• প্রতি রেফারে বোনাস: <b>+{referral_reward_points}</b> পয়েন্ট\n"
            f"• সর্বনিম্ন রিডিম পয়েন্ট: <b>{redeem_min_points}</b> পয়েন্ট\n\n"
            f"<i>রিডিম করতে লিখুন:</i> <code>redeem DAYS</code> (যেমন: <code>redeem 7</code>)",
            reply_keyboard=get_main_kb(uid)
        )
    elif t == "⍟ Redeem / Plans":
        pts = user_points.get(uid, 0)
        plan_lines = "\n".join(f"• <b>{d} দিন</b> প্রিমিয়াম = <code>{p}</code> পয়েন্ট" for d, p in sorted(subscription_plans.items()))
        raw_send(
            m.chat.id,
            f"⍟ <b>সাবস্ক্রিপশন প্ল্যান ও পয়েন্ট রিডিম</b>\n\n"
            f"• আপনার বর্তমান পয়েন্ট: <b>{pts}</b>\n\n"
            f"<b>উপলব্ধ প্ল্যান:</b>\n{plan_lines}\n\n"
            f"পয়েন্ট দিয়ে সাবস্ক্রিপশন নিতে পাঠান: <code>redeem DAYS</code>\n"
            f"যেমন: <code>redeem 7</code>",
            reply_keyboard=get_main_kb(uid)
        )
    elif t in ["💎 Price & Referral", "🔗 Ref Config"]:
        if uid not in admin_ids:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        send_long_text(m.chat.id, build_plans_and_referral_text(), reply_keyboard=get_admin_panel_kb())
    elif t == "⎘ Upload File":
        limit = get_user_file_limit(uid); curr = get_user_file_count(uid)
        if curr >= limit:
            lim_str = str(limit) if limit != float('inf') else "আনলিমিটেড"
            raw_send(m.chat.id, f"{PEM['warn']} আপনার ফাইল লিমিট পূর্ণ ({curr}/{lim_str})।", reply_keyboard=get_main_kb(uid)); return
        raw_send(m.chat.id,
                 f"{PEM['file']} .py, .js অথবা .zip ফাইল পাঠান।\n{PEM['warn']} অটো-স্ক্যান ও অ্যাডমিন অ্যাপ্রুভাল প্রয়োজন।",
                 reply_keyboard=get_main_kb(uid))
    elif t == "⎅ Check Files":
        files = user_files.get(uid, [])
        if not files:
            raw_send(m.chat.id, f"{PEM['file']} আপনার কোনো ফাইল নেই।", reply_keyboard=get_main_kb(uid)); return
        msg = f"{PEM['file']} <b>আপনার ফাইলসমূহ:</b>\n\n"
        kb = []
        for fn, ft in sorted(files):
            r = is_bot_running(uid, fn)
            icon = "🟢" if r else "🔴"
            msg += f"{icon} <code>{fn}</code> ({ft})\n"
            kb.append([rbtn(f"{'Stop' if r else 'Start'} {fn}", "6111726981760423576" if not r else "6311965254817423602",
                           "danger" if r else "success"),
                       rbtn(f"Delete {fn}", "6188343249791358585", "danger")])
        kb.append([rbtn("🔙 Back", "6109360506319935223", "primary")])
        raw_send(m.chat.id, msg, reply_keyboard=kb)
    elif t == "⎙ All Hosted Files":
        if uid not in admin_ids:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        send_long_text(m.chat.id, build_all_hosted_files_report(), reply_keyboard=get_admin_panel_kb())
    elif t == "⏳ Pending Queue":
        if uid not in admin_ids:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        send_long_text(m.chat.id, build_pending_queue_report(), reply_keyboard=get_admin_panel_kb())
    elif t == "⏍ Premium List":
        if uid not in admin_ids:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        send_long_text(m.chat.id, build_premium_list_report(), reply_keyboard=get_admin_panel_kb())
    elif t == "⛔ Banned Users":
        if uid not in admin_ids:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        send_long_text(m.chat.id, build_banned_users_report(), reply_keyboard=get_admin_panel_kb())
    elif t == "🛑 Stop All Running":
        if uid not in admin_ids:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        stopped = 0
        for k in list(bot_scripts.keys()):
            pi = bot_scripts.pop(k, None)
            if pi:
                kill_process_tree(pi)
                stopped += 1
        raw_send(m.chat.id, f"{PEM['ok']} <b>{stopped}টি</b> চলমান স্ক্রিপ্ট বন্ধ করা হয়েছে।", reply_keyboard=get_admin_panel_kb())
    elif t == "🧹 Clean Missing":
        if uid not in admin_ids:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        cleaned = 0
        for owner_id, files in list(user_files.items()):
            for fn, _ in list(files):
                fp = os.path.join(get_user_folder(owner_id), fn)
                if not os.path.exists(fp):
                    remove_user_file_db(owner_id, fn)
                    cleaned += 1
        raw_send(m.chat.id, f"{PEM['ok']} <b>{cleaned}টি</b> অনুপস্থিত ফাইলের রেকর্ড পরিষ্কার করা হয়েছে।", reply_keyboard=get_admin_panel_kb())
    elif t == "⍞ Bot Speed":
        t0 = time.time()
        wm = bot.reply_to(m, f"{PEM['wait']} স্পিড যাচাই করা হচ্ছে...", parse_mode='HTML')
        try:
            bot.send_chat_action(m.chat.id, 'typing')
            rt = round((time.time() - t0) * 1000, 2)
            st = f"{PEM['check']} আনলকড" if not bot_locked else f"{PEM['warn']} লকড"
            if uid == OWNER_ID: lvl = f"{PEM['crown']} ওনার"
            elif uid in admin_ids: lvl = f"{PEM['admin']} অ্যাডমিন"
            elif uid in user_subscriptions and user_subscriptions[uid].get('expiry', datetime.min) > datetime.now(): lvl = f"{PEM['check']} প্রিমিয়াম"
            else: lvl = f"{PEM['user']} ফ্রি"
            bot.edit_message_text(f"{PEM['rocket']} স্পিড: {rt} ms\n🚦 অবস্থা: {st}\n👤 লেভেল: {lvl}",
                                  m.chat.id, wm.message_id, parse_mode='HTML')
        except: pass
    elif t == "⏧ Contact Owner":
        raw_send(m.chat.id, f"{PEM['msg']} <b>ওনারের সাথে যোগাযোগ করুন:</b>\nhttps://t.me/{YOUR_USERNAME.replace('@', '')}",
                 reply_keyboard=get_main_kb(uid))
    elif t == "⎙ Info & FAQs":
        txt = (
            f"{PEM['pin']} <b>তথ্য ও সাধারণ প্রশ্নোত্তর</b>\n\n"
            f"{PEM['rocket']} <b>এই বট কীভাবে ব্যবহার করবেন?</b>\n"
            f"আপনি Python (.py) বা JavaScript (.js) ফাইল আপলোড করতে পারেন। অ্যাডমিন কোড যাচাই ও অ্যাপ্রুভ করলে ২৪/৭ চলবে।\n\n"
            f"{PEM['gear']} <b>এটি কি নিরাপদ?</b>\n"
            f"হ্যাঁ, সব ফাইল স্বয়ংক্রিয়ভাবে স্ক্যান করা হয় এবং চালানোর আগে অ্যাডমিন ম্যানুয়ালি অ্যাপ্রুভ করেন।\n\n"
            f"{PEM['file']} <b>ফাইল লিমিট ও রেফারেল:</b>\n"
            f"ফ্রি ইউজাররা সর্বোচ্চ ৩টি এবং প্রিমিয়াম ইউজাররা সর্বোচ্চ ১৫টি বট হোস্ট করতে পারেন। রেফার করে পয়েন্ট জমিয়ে সাবস্ক্রিপশন রিডিম করা যায়।\n\n"
            f"{PEM['msg']} <b>সাপোর্ট:</b>\n"
            f"কোনো সাহায্যের প্রয়োজন হলে ওনারের সাথে যোগাযোগ করুন।"
        )
        raw_send(m.chat.id, txt, reply_keyboard=get_main_kb(uid))
    elif t == "⎔ Statistics":
        total_users = len(active_users)
        total_files = sum(len(f) for f in user_files.values())
        running = 0; mine = 0
        for k, v in list(bot_scripts.items()):
            owner, _ = k.split('_', 1)
            if is_bot_running(int(owner), v['file_name']):
                running += 1
                if int(owner) == uid: mine += 1
        msg = (f"{PEM['admin']} <b>পরিসংখ্যান:</b>\n\n"
               f"{PEM['user']} মোট ইউজার: {total_users}\n"
               f"{PEM['file']} মোট ফাইল: {total_files}\n"
               f"🟢 চালু আছে: {running}\n"
               f"{PEM['wait']} পেন্ডিং: {len(pending_approvals)}\n")
        if uid in admin_ids:
            msg += (f"⛔ ব্যানকৃত: {len(banned_users)}\n"
                    f"🔒 বট অবস্থা: {'লকড' if bot_locked else 'আনলকড'}\n"
                    f"☁️ Firebase: {'Active' if firebase_enabled else 'Local'}\n"
                    f"🤖 আপনার বট: {mine}")
        else:
            msg += f"🤖 আপনার বট: {mine}"
        raw_send(m.chat.id, msg, reply_keyboard=get_main_kb(uid))
    elif t == "⏍ Subscriptions":
        if uid not in admin_ids: raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        raw_send(m.chat.id,
                 f"{PEM['money']} <b>সাবস্ক্রিপশন ও প্রাইজ ম্যানেজমেন্ট</b>\n\n"
                 f"পাঠান: <code>addsub ID DAYS</code>\n"
                 f"পাঠান: <code>removesub ID</code>\n"
                 f"পাঠান: <code>checksub ID</code>\n"
                 f"পাঠান: <code>setprice DAYS POINTS</code>\n"
                 f"পাঠান: <code>prices</code> / <code>premlist</code>",
                 reply_keyboard=get_admin_panel_kb())
    elif t == "⏍ My Account":
        raw_send(
            m.chat.id,
            f"{PEM['user']} <b>আমার অ্যাকাউন্ট</b>\n\n"
            f"ID: <code>{uid}</code>\n"
            f"পয়েন্ট: <code>{user_points.get(uid, 0)}</code>\n"
            f"মোট রেফার: <code>{referral_counts.get(uid, 0)}</code>\n"
            f"অবস্থা: সক্রিয়",
            reply_keyboard=get_main_kb(uid)
        )
    elif t == "◈ Broadcast":
        if uid not in admin_ids: raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        msg = bot.reply_to(m, f"{PEM['msg']} ব্রডকাস্ট মেসেজ পাঠান।\nবাতিল করতে /cancel লিখুন।", parse_mode='HTML')
        bot.register_next_step_handler(msg, process_broadcast)
    elif t == "✧ Lock Bot":
        if uid not in admin_ids: raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        bot_locked = not bot_locked
        save_setting_db("bot_locked", "1" if bot_locked else "0")
        raw_send(m.chat.id, f"{'🔒 বট লক করা হয়েছে।' if bot_locked else '🔓 বট আনলক করা হয়েছে।'}", reply_keyboard=get_main_kb(uid))
    elif t in ["🟢 Running All Code", "🟢 Run All"]:
        if uid not in admin_ids: raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        run_all_scripts(m)
    elif t == "♛ Admin Panel":
        if uid not in admin_ids: raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        raw_send(m.chat.id,
                 f"{PEM['crown']} <b>সম্পূর্ণ অ্যাডমিন কন্ট্রোল প্যানেল</b>\n\n"
                 f"<b>অ্যাডমিন:</b> <code>addadmin ID</code> | <code>removeadmin ID</code> | <code>listadmins</code>\n"
                 f"<b>সাবস্ক্রিপশন ও প্রাইজ:</b> <code>addsub ID DAYS</code> | <code>removesub ID</code> | <code>setprice DAYS PTS</code> | <code>prices</code> | <code>premlist</code>\n"
                 f"<b>রেফারেল:</b> <code>setref PTS</code> | <code>setredeem PTS</code> | <code>givepts ID PTS</code>\n"
                 f"<b>ব্যান:</b> <code>ban ID [reason]</code> | <code>unban ID</code> | <code>banlist</code>\n"
                 f"<b>ফাইল/কন্ট্রোল:</b> <code>hostedfiles</code> | <code>deluserfile ID fn</code> | <code>userinfo ID</code> | <code>getlog [ID] fn</code> | <code>dm ID msg</code>",
                 reply_keyboard=get_admin_panel_kb())
    elif t == "⊕ ADD CHANNEL":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['pin']} Channel/group @username বা public t.me link পাঠান।\n{PEM['warn']} Member check-এর জন্য bot-কে ওই channel/group-এ admin রাখুন।\nবাতিল করতে /cancel লিখুন।", parse_mode='HTML')
        bot.register_next_step_handler(msg, process_add_channel)
    elif t == "⊖ REMOVE CHANNEL":
        if uid not in admin_ids: return
        channels = get_force_channels()
        if not channels:
            raw_send(m.chat.id, f"{PEM['warn']} কোনো চ্যানেল যোগ করা নেই।", reply_keyboard=get_admin_panel_kb()); return
        kb = [[rbtn(f"✧ Remove {title}", "6188343249791358585", "danger")] for _, title, _ in channels]
        kb.append([rbtn("🔙 Back", "6109360506319935223", "primary")])
        raw_send(m.chat.id, f"{PEM['rem']} <b>রিমুভ করার জন্য চ্যানেল নির্বাচন করুন:</b>", reply_keyboard=kb)
    elif t == "🔙 Back":
        raw_send(m.chat.id, f"{PEM['pin']} মূল মেনু।", reply_keyboard=get_main_kb(uid))

# --- User Redeem Command ---
@bot.message_handler(func=lambda m: m.text and m.text.lower().startswith("redeem "))
def handle_user_redeem(m):
    uid = m.from_user.id
    if is_user_banned(uid):
        return
    parts = m.text.strip().split()
    if len(parts) != 2 or not parts[1].isdigit():
        raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>redeem DAYS</code> (যেমন: <code>redeem 7</code>)", reply_keyboard=get_main_kb(uid))
        return
    days = int(parts[1])
    if days not in subscription_plans:
        avail = ", ".join(str(d) for d in sorted(subscription_plans.keys()))
        raw_send(m.chat.id, f"{PEM['warn']} এই দিনটির প্ল্যান নেই। উপলব্ধ প্ল্যান: <code>{avail}</code>", reply_keyboard=get_main_kb(uid))
        return
    cost = subscription_plans[days]
    curr_pts = user_points.get(uid, 0)
    if curr_pts < redeem_min_points or curr_pts < cost:
        raw_send(
            m.chat.id,
            f"{PEM['no']} পর্যাপ্ত পয়েন্ট নেই!\n"
            f"• প্রয়োজনীয় পয়েন্ট: <b>{cost}</b> (সর্বনিম্ন রিডিম: <b>{redeem_min_points}</b>)\n"
            f"• আপনার বর্তমান পয়েন্ট: <b>{curr_pts}</b>",
            reply_keyboard=get_main_kb(uid)
        )
        return
    add_user_points_db(uid, -cost)
    start_dt = datetime.now()
    curr_exp = user_subscriptions.get(uid, {}).get('expiry')
    if curr_exp and curr_exp > start_dt:
        start_dt = curr_exp
    new_exp = start_dt + timedelta(days=days)
    save_subscription(uid, new_exp)
    raw_send(
        m.chat.id,
        f"{PEM['ok']} <b>সাবস্ক্রিপশন রিডিম সফল!</b>\n\n"
        f"• যুক্ত হয়েছে: <b>{days} দিন</b> প্রিমিয়াম\n"
        f"• খরচ হয়েছে: <code>{cost}</code> পয়েন্ট\n"
        f"• অবশিষ্ট পয়েন্ট: <code>{user_points.get(uid, 0)}</code>\n"
        f"• মেয়াদ শেষ: <b>{new_exp:%Y-%m-%d}</b>",
        reply_keyboard=get_main_kb(uid)
    )

# --- Remove Force Channel Buttons ---
@bot.message_handler(func=lambda m: m.text and m.text.startswith("✧ Remove "))
def handle_remove_force_channel(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    title = m.text[len("✧ Remove "):].strip()
    found = next((x for x in get_force_channels() if x[1] == title), None)
    if not found:
        raw_send(m.chat.id, f"{PEM['no']} চ্যানেল পাওয়া যায়নি।", reply_keyboard=get_admin_panel_kb()); return
    remove_force_channel_db(found[0])
    raw_send(m.chat.id, f"{PEM['ok']} রিমুভ করা হয়েছে: <b>{title}</b>", reply_keyboard=get_admin_panel_kb())

# --- File Control via Text Commands ---
@bot.message_handler(func=lambda m: m.text and (
    m.text.startswith("Start ") or m.text.startswith("Stop ") or
    m.text.startswith("Restart ") or m.text.startswith("restart ") or
    m.text.startswith("Delete ") or m.text.startswith("Logs ")
))
def handle_file_cmd(m):
    global bot_locked
    uid = m.from_user.id
    if is_user_banned(uid):
        rsn = banned_users.get(uid, {}).get('reason', 'অ্যাডমিন কর্তৃক ব্যানকৃত')
        raw_send(m.chat.id, f"⛔ <b>আপনি এই বট ব্যবহারে ব্যানকৃত!</b>\nকারণ: {rsn}")
        return
    if uid not in admin_ids and not user_joined_required_channels(uid):
        send_force_join_prompt(m.chat.id, uid); return
    parts = m.text.split(maxsplit=1)
    if len(parts) != 2: return
    action = parts[0].lower()
    raw_target = parts[1].strip()

    target_owner = None
    fn = raw_target
    if action == "delete" and "/" in raw_target and uid in admin_ids:
        maybe_uid, maybe_fn = raw_target.split("/", 1)
        if maybe_uid.isdigit():
            target_owner = int(maybe_uid)
            fn = maybe_fn.strip()

    owner = target_owner
    if owner is None:
        if uid in user_files and any(f[0] == fn for f in user_files[uid]):
            owner = uid
        else:
            for o, files in user_files.items():
                if any(f[0] == fn for f in files):
                    owner = o
                    break
    if owner is None:
        raw_send(m.chat.id, f"{PEM['no']} ফাইল পাওয়া যায়নি।", reply_keyboard=get_main_kb(uid)); return
    if not (uid == owner or uid in admin_ids):
        raw_send(m.chat.id, f"{PEM['no']} এটি আপনার ফাইল নয়।", reply_keyboard=get_main_kb(uid)); return

    folder = get_user_folder(owner); fp = os.path.join(folder, fn)
    ft = next((f[1] for f in user_files.get(owner, []) if f[0] == fn), 'py')

    if action == "start":
        if is_bot_running(owner, fn):
            raw_send(m.chat.id, f"{PEM['warn']} এটি ইতিমধ্যে চালু আছে।", reply_keyboard=get_main_kb(uid)); return
        if not os.path.exists(fp):
            raw_send(m.chat.id, f"{PEM['no']} ফাইলটি সার্ভার ফোল্ডারে নেই।", reply_keyboard=get_main_kb(uid))
            remove_user_file_db(owner, fn); return
        if ft == 'py':
            threading.Thread(target=run_script, args=(fp, owner, folder, fn, m)).start()
        elif ft == 'js':
            threading.Thread(target=run_js_script, args=(fp, owner, folder, fn, m)).start()
    elif action == "restart":
        raw_send(m.chat.id, f"{PEM['wait']} <code>{fn}</code> রিস্টার্ট করা হচ্ছে...", reply_keyboard=get_main_kb(uid))
        threading.Thread(target=restart_script_thread, args=(owner, fn, m)).start()
    elif action == "stop":
        if not stop_script_if_running(owner, fn):
            raw_send(m.chat.id, f"{PEM['warn']} এটি ইতিমধ্যে বন্ধ আছে।", reply_keyboard=get_main_kb(uid)); return
        raw_send(m.chat.id, f"{PEM['ok']} {fn} বন্ধ করা হয়েছে।", reply_keyboard=get_main_kb(uid))
    elif action == "delete":
        delete_hosted_file_completely(owner, fn)
        raw_send(m.chat.id, f"{PEM['ok']} {fn} মুছে ফেলা হয়েছে (ইউজার: <code>{owner}</code>)।", reply_keyboard=get_main_kb(uid))
    elif action == "logs":
        lp = os.path.join(folder, f"{os.path.splitext(fn)[0]}.log")
        if not os.path.exists(lp):
            raw_send(m.chat.id, f"{PEM['no']} কোনো লগ নেই।", reply_keyboard=get_main_kb(uid)); return
        try:
            content = ""; fs = os.path.getsize(lp)
            max_kb = 100; max_msg = 3800
            if fs == 0: content = "(খালি)"
            elif fs > max_kb * 1024:
                with open(lp, 'rb') as f:
                    f.seek(-max_kb * 1024, os.SEEK_END)
                    content = f.read().decode('utf-8', errors='ignore')
                content = f"(শেষ {max_kb} KB)\n...\n" + content
            else:
                with open(lp, 'r', encoding='utf-8', errors='ignore') as f: content = f.read()
            if len(content) > max_msg:
                content = content[-max_msg:]
                nl = content.find('\n')
                if nl != -1: content = "...\n" + content[nl+1:]
            if not content.strip(): content = "(কোনো তথ্য নেই)"
            raw_send(m.chat.id, f"{PEM['file']} <b>{fn}</b> এর লগ:\n<pre>{content}</pre>",
                     reply_keyboard=get_main_kb(uid))
        except Exception as e:
            raw_send(m.chat.id, f"{PEM['no']} এরর: {e}", reply_keyboard=get_main_kb(uid))

# --- Text commands for admin panel ---
@bot.message_handler(func=lambda m: m.text and (
    m.text.startswith("addadmin ") or m.text.startswith("removeadmin ") or
    m.text.lower() == "listadmins" or m.text.lower() == "hostedfiles" or
    m.text.lower() == "prices" or
    m.text.lower().startswith("setprice ") or
    m.text.lower().startswith("setref ") or
    m.text.lower().startswith("setredeem ") or
    m.text.lower().startswith("givepts ") or
    m.text.lower().startswith("deluserfile ") or
    m.text.lower().startswith("ban ") or m.text.lower().startswith("unban ") or
    m.text.lower() == "banlist" or m.text.lower() == "premlist" or
    m.text.lower().startswith("userinfo ") or
    m.text.lower().startswith("getlog ") or
    m.text.lower().startswith("dm ") or
    m.text.startswith("addsub ") or m.text.startswith("removesub ") or
    m.text.startswith("checksub ")
))
def handle_admin_cmd(m):
    global referral_reward_points, redeem_min_points, subscription_plans
    uid = m.from_user.id
    if uid not in admin_ids:
        raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
    txt = m.text.strip()
    low = txt.lower()

    if low == "prices":
        send_long_text(m.chat.id, build_plans_and_referral_text(), reply_keyboard=get_admin_panel_kb())
        return

    if low.startswith("setprice "):
        parts = txt.split()
        if len(parts) != 3 or not parts[1].isdigit() or not parts[2].isdigit():
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>setprice DAYS POINTS</code> (যেমন: <code>setprice 30 90</code>)", reply_keyboard=get_admin_panel_kb())
            return
        d_val = int(parts[1])
        p_val = int(parts[2])
        if d_val <= 0 or p_val <= 0:
            raw_send(m.chat.id, f"{PEM['no']} দিন ও পয়েন্ট ০-এর চেয়ে বড় হতে হবে।", reply_keyboard=get_admin_panel_kb())
            return
        subscription_plans[d_val] = p_val
        subscription_plans = dict(sorted(subscription_plans.items()))
        save_setting_db("subscription_plans", json.dumps(subscription_plans))
        raw_send(m.chat.id, f"{PEM['ok']} প্রাইজ আপডেট হয়েছে: <b>{d_val} দিন</b> = <code>{p_val}</code> পয়েন্ট", reply_keyboard=get_admin_panel_kb())
        return

    if low.startswith("setref "):
        parts = txt.split()
        if len(parts) != 2 or not parts[1].isdigit():
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>setref POINTS</code>", reply_keyboard=get_admin_panel_kb())
            return
        referral_reward_points = int(parts[1])
        save_setting_db("referral_reward_points", str(referral_reward_points))
        raw_send(m.chat.id, f"{PEM['ok']} প্রতি রেফার বোনাস সেট হয়েছে: <code>{referral_reward_points}</code> পয়েন্ট", reply_keyboard=get_admin_panel_kb())
        return

    if low.startswith("setredeem "):
        parts = txt.split()
        if len(parts) != 2 or not parts[1].isdigit():
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>setredeem POINTS</code>", reply_keyboard=get_admin_panel_kb())
            return
        redeem_min_points = int(parts[1])
        save_setting_db("redeem_min_points", str(redeem_min_points))
        raw_send(m.chat.id, f"{PEM['ok']} সর্বনিম্ন রিডিম পয়েন্ট সেট হয়েছে: <code>{redeem_min_points}</code> পয়েন্ট", reply_keyboard=get_admin_panel_kb())
        return

    if low.startswith("givepts "):
        parts = txt.split()
        if len(parts) != 3 or not parts[1].isdigit():
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>givepts USER_ID POINTS</code>", reply_keyboard=get_admin_panel_kb())
            return
        target_u = int(parts[1])
        try:
            delta_p = int(parts[2])
        except ValueError:
            raw_send(m.chat.id, f"{PEM['no']} সঠিক পয়েন্ট সংখ্যা দিন।", reply_keyboard=get_admin_panel_kb())
            return
        new_p = add_user_points_db(target_u, delta_p)
        raw_send(m.chat.id, f"{PEM['ok']} ইউজার <code>{target_u}</code>-এর নতুন পয়েন্ট: <code>{new_p}</code>", reply_keyboard=get_admin_panel_kb())
        return

    if low == "hostedfiles":
        send_long_text(m.chat.id, build_all_hosted_files_report(), reply_keyboard=get_admin_panel_kb())
        return

    if low == "premlist":
        send_long_text(m.chat.id, build_premium_list_report(), reply_keyboard=get_admin_panel_kb())
        return

    if low == "banlist":
        send_long_text(m.chat.id, build_banned_users_report(), reply_keyboard=get_admin_panel_kb())
        return

    if low.startswith("userinfo "):
        parts = txt.split(maxsplit=1)
        if len(parts) != 2 or not parts[1].isdigit():
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>userinfo USER_ID</code>", reply_keyboard=get_admin_panel_kb())
            return
        send_long_text(m.chat.id, build_user_info_report(int(parts[1])), reply_keyboard=get_admin_panel_kb())
        return

    if low.startswith("getlog "):
        parts = txt.split()
        if len(parts) == 3 and parts[1].isdigit():
            target_uid = int(parts[1])
            fn = parts[2].strip()
        elif len(parts) == 2:
            target_uid = uid
            fn = parts[1].strip()
        else:
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>getlog [USER_ID] filename</code>", reply_keyboard=get_admin_panel_kb())
            return
        lp = os.path.join(get_user_folder(target_uid), f"{os.path.splitext(fn)[0]}.log")
        if not os.path.exists(lp):
            raw_send(m.chat.id, f"{PEM['no']} লগ ফাইল পাওয়া যায়নি।", reply_keyboard=get_admin_panel_kb())
            return
        try:
            with open(lp, "rb") as f:
                bot.send_document(m.chat.id, f, caption=f"{PEM['file']} লগ: {fn} (ইউজার: {target_uid})")
        except Exception as e:
            raw_send(m.chat.id, f"{PEM['no']} লগ পাঠানো যায়নি: {e}", reply_keyboard=get_admin_panel_kb())
        return

    if low.startswith("dm "):
        parts = txt.split(maxsplit=2)
        if len(parts) != 3 or not parts[1].isdigit():
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>dm USER_ID message</code>", reply_keyboard=get_admin_panel_kb())
            return
        target_uid = int(parts[1])
        dm_body = parts[2].strip()
        try:
            bot.send_message(target_uid, f"{PEM['msg']} <b>অ্যাডমিনের মেসেজ:</b>\n\n{dm_body}", parse_mode='HTML')
            raw_send(m.chat.id, f"{PEM['ok']} <code>{target_uid}</code>-কে DM পাঠানো হয়েছে।", reply_keyboard=get_admin_panel_kb())
        except Exception as e:
            raw_send(m.chat.id, f"{PEM['no']} DM পাঠানো যায়নি: {e}", reply_keyboard=get_admin_panel_kb())
        return

    if low.startswith("ban "):
        parts = txt.split(maxsplit=2)
        if len(parts) < 2 or not parts[1].isdigit():
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>ban USER_ID [reason]</code>", reply_keyboard=get_admin_panel_kb())
            return
        target_uid = int(parts[1])
        reason = parts[2].strip() if len(parts) == 3 else "অ্যাডমিন কর্তৃক ব্যানকৃত"
        if target_uid in admin_ids:
            raw_send(m.chat.id, f"{PEM['warn']} অ্যাডমিন বা ওনারকে ব্যান করা যাবে না।", reply_keyboard=get_admin_panel_kb())
            return
        ban_user_db(target_uid, reason)
        stopped = stop_user_running_scripts(target_uid)
        raw_send(m.chat.id,
                 f"{PEM['ok']} ইউজার <code>{target_uid}</code> ব্যান করা হয়েছে।\nকারণ: {reason}\nবন্ধ হওয়া বট: {stopped}টি",
                 reply_keyboard=get_admin_panel_kb())
        try:
            bot.send_message(target_uid, f"⛔ <b>আপনাকে ব্যান করা হয়েছে!</b>\nকারণ: {reason}", parse_mode='HTML')
        except: pass
        return

    if low.startswith("unban "):
        parts = txt.split(maxsplit=1)
        if len(parts) != 2 or not parts[1].isdigit():
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>unban USER_ID</code>", reply_keyboard=get_admin_panel_kb())
            return
        target_uid = int(parts[1])
        if unban_user_db(target_uid):
            raw_send(m.chat.id, f"{PEM['ok']} ইউজার <code>{target_uid}</code> আনব্যান করা হয়েছে।", reply_keyboard=get_admin_panel_kb())
            try:
                bot.send_message(target_uid, f"✅ <b>আপনার ব্যান তুলে নেওয়া হয়েছে!</b>", parse_mode='HTML')
            except: pass
        else:
            raw_send(m.chat.id, f"{PEM['warn']} ইউজার <code>{target_uid}</code> ব্যান অবস্থায় নেই।", reply_keyboard=get_admin_panel_kb())
        return

    if low.startswith("deluserfile "):
        parts = txt.split(maxsplit=2)
        if len(parts) != 3 or not parts[1].isdigit():
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: <code>deluserfile USER_ID filename</code>", reply_keyboard=get_admin_panel_kb())
            return
        target_uid = int(parts[1])
        target_fn = parts[2].strip()
        exists_in_db = any(f[0] == target_fn for f in user_files.get(target_uid, []))
        fp = os.path.join(get_user_folder(target_uid), target_fn)
        if not exists_in_db and not os.path.exists(fp):
            raw_send(m.chat.id, f"{PEM['no']} ইউজার <code>{target_uid}</code>-এর <code>{target_fn}</code> ফাইলটি পাওয়া যায়নি।", reply_keyboard=get_admin_panel_kb())
            return
        delete_hosted_file_completely(target_uid, target_fn)
        raw_send(m.chat.id, f"{PEM['ok']} ইউজার <code>{target_uid}</code>-এর <code>{target_fn}</code> ফাইল মুছে ফেলা হয়েছে।", reply_keyboard=get_admin_panel_kb())
        return

    if low == "listadmins":
        lst = "\n".join(f"- <code>{a}</code> {'(ওনার)' if a == OWNER_ID else ''}" for a in sorted(admin_ids))
        if not lst: lst = "(নেই)"
        raw_send(m.chat.id, f"{PEM['crown']} <b>অ্যাডমিন তালিকা:</b>\n\n{lst}", reply_keyboard=get_main_kb(uid))
        return

    if low.startswith("addadmin "):
        if uid != OWNER_ID:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র ওনারের জন্য।", reply_keyboard=get_main_kb(uid)); return
        try:
            nid = int(txt.split()[1])
            if nid == OWNER_ID or nid in admin_ids:
                raw_send(m.chat.id, f"{PEM['warn']} তিনি ইতিমধ্যে অ্যাডমিন।", reply_keyboard=get_main_kb(uid)); return
            add_admin_db(nid)
            raw_send(m.chat.id, f"{PEM['ok']} <code>{nid}</code>-কে অ্যাডমিন করা হয়েছে।", reply_keyboard=get_main_kb(uid))
            try: bot.send_message(nid, f"{PEM['crown']} আপনাকে অ্যাডমিন করা হয়েছে!", parse_mode='HTML')
            except: pass
        except:
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: addadmin ID", reply_keyboard=get_main_kb(uid))
        return

    if low.startswith("removeadmin "):
        if uid != OWNER_ID:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র ওনারের জন্য।", reply_keyboard=get_main_kb(uid)); return
        try:
            rid = int(txt.split()[1])
            if remove_admin_db(rid):
                raw_send(m.chat.id, f"{PEM['ok']} <code>{rid}</code>-এর অ্যাডমিন পদ সরানো হয়েছে।", reply_keyboard=get_main_kb(uid))
            else:
                raw_send(m.chat.id, f"{PEM['warn']} তিনি অ্যাডমিন নন।", reply_keyboard=get_main_kb(uid))
        except:
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: removeadmin ID", reply_keyboard=get_main_kb(uid))
        return

    if low.startswith("addsub "):
        try:
            parts = txt.split()
            sid = int(parts[1]); days = int(parts[2])
            if sid <= 0 or days <= 0: raise ValueError()
            ce = user_subscriptions.get(sid, {}).get('expiry')
            start = datetime.now()
            if ce and ce > start: start = ce
            ne = start + timedelta(days=days)
            save_subscription(sid, ne)
            raw_send(m.chat.id, f"{PEM['ok']} সাবস্ক্রিপশন যোগ হয়েছে। মেয়াদ শেষ: {ne:%Y-%m-%d}", reply_keyboard=get_main_kb(uid))
            try: bot.send_message(sid, f"{PEM['money']} আপনার প্রিমিয়াম সাবস্ক্রিপশন চালু হয়েছে! মেয়াদ শেষ: {ne:%Y-%m-%d}।", parse_mode='HTML')
            except: pass
        except:
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: addsub ID DAYS", reply_keyboard=get_main_kb(uid))
        return

    if low.startswith("removesub "):
        try:
            sid = int(txt.split()[1])
            remove_subscription_db(sid)
            raw_send(m.chat.id, f"{PEM['ok']} সাবস্ক্রিপশন সরানো হয়েছে।", reply_keyboard=get_main_kb(uid))
            try: bot.send_message(sid, f"{PEM['no']} আপনার সাবস্ক্রিপশন বাতিল করা হয়েছে।", parse_mode='HTML')
            except: pass
        except:
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: removesub ID", reply_keyboard=get_main_kb(uid))
        return

    if low.startswith("checksub "):
        try:
            sid = int(txt.split()[1])
            if sid in user_subscriptions:
                e = user_subscriptions[sid].get('expiry')
                if e:
                    if e > datetime.now():
                        dl = (e - datetime.now()).days
                        raw_send(m.chat.id, f"{PEM['ok']} <code>{sid}</code> সক্রিয়। মেয়াদ শেষ: {e:%Y-%m-%d} ({dl} দিন বাকি)", reply_keyboard=get_main_kb(uid))
                    else:
                        raw_send(m.chat.id, f"{PEM['warn']} <code>{sid}</code>-এর মেয়াদ শেষ হয়েছে।", reply_keyboard=get_main_kb(uid))
                        remove_subscription_db(sid)
                else:
                    raw_send(m.chat.id, f"{PEM['warn']} মেয়াদের তথ্য পাওয়া যায়নি।", reply_keyboard=get_main_kb(uid))
            else:
                raw_send(m.chat.id, f"{PEM['user']} কোনো সাবস্ক্রিপশন নেই।", reply_keyboard=get_main_kb(uid))
        except:
            raw_send(m.chat.id, f"{PEM['no']} ব্যবহার: checksub ID", reply_keyboard=get_main_kb(uid))
        return

# --- Document Handler ---
@bot.message_handler(content_types=['document'])
def handle_doc(m):
    uid = m.from_user.id
    doc = m.document
    if is_user_banned(uid):
        rsn = banned_users.get(uid, {}).get('reason', 'অ্যাডমিন কর্তৃক ব্যানকৃত')
        raw_send(m.chat.id, f"⛔ <b>আপনি এই বট ব্যবহারে ব্যানকৃত!</b>\nকারণ: {rsn}")
        return
    if uid not in admin_ids and not user_joined_required_channels(uid):
        send_force_join_prompt(m.chat.id, uid); return
    if bot_locked and uid not in admin_ids:
        raw_send(m.chat.id, f"{PEM['warn']} বটটি লক করা আছে।", reply_keyboard=get_main_kb(uid)); return
    limit = get_user_file_limit(uid); curr = get_user_file_count(uid)
    if curr >= limit:
        lim_str = str(limit) if limit != float('inf') else "আনলিমিটেড"
        raw_send(m.chat.id, f"{PEM['warn']} আপনার ফাইল লিমিট পূর্ণ ({curr}/{lim_str})।", reply_keyboard=get_main_kb(uid)); return
    fn = doc.file_name
    if not fn: raw_send(m.chat.id, f"{PEM['no']} ফাইলের নাম পাওয়া যায়নি।", reply_keyboard=get_main_kb(uid)); return
    ext = os.path.splitext(fn)[1].lower()
    if ext not in ['.py', '.js', '.zip']:
        raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র .py, .js, .zip ফাইল গ্রহণযোগ্য।", reply_keyboard=get_main_kb(uid)); return
    if doc.file_size > 20 * 1024 * 1024:
        raw_send(m.chat.id, f"{PEM['no']} ফাইলের সর্বোচ্চ সাইজ ২০ MB।", reply_keyboard=get_main_kb(uid)); return
    try:
        wm = bot.reply_to(m, f"{PEM['wait']} `{fn}` ডাউনলোড হচ্ছে...", parse_mode='HTML')
        fi = bot.get_file(doc.file_id)
        content = bot.download_file(fi.file_path)
        bot.edit_message_text(f"{PEM['ok']} ডাউনলোড সম্পন্ন। স্ক্যান ও প্রসেস হচ্ছে...", m.chat.id, wm.message_id, parse_mode='HTML')
        folder = get_user_folder(uid)
        if ext == '.zip':
            handle_zip(content, fn, m)
        else:
            fp = os.path.join(folder, fn)
            with open(fp, 'wb') as f: f.write(content)
            if ext == '.js': handle_js(fp, uid, folder, fn, m)
            elif ext == '.py': handle_py(fp, uid, folder, fn, m)
    except telebot.apihelper.ApiTelegramException as e:
        if "file is too big" in str(e).lower():
            raw_send(m.chat.id, f"{PEM['no']} ফাইলটি অনেক বড়।", reply_keyboard=get_main_kb(uid))
        else:
            raw_send(m.chat.id, f"{PEM['no']} টেলিগ্রাম এরর: {e}", reply_keyboard=get_main_kb(uid))
    except Exception as e:
        logger.error(f"doc err: {e}", exc_info=True)
        raw_send(m.chat.id, f"{PEM['no']} এরর: {e}", reply_keyboard=get_main_kb(uid))

# --- Broadcast ---
def process_broadcast(m):
    uid = m.from_user.id
    if uid not in admin_ids: raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
    if m.text and m.text.lower() == '/cancel': raw_send(m.chat.id, "বাতিল করা হয়েছে।", reply_keyboard=get_main_kb(uid)); return
    content = m.text
    if not content and not (m.photo or m.video or m.document or m.sticker):
        raw_send(m.chat.id, f"{PEM['no']} মেসেজ খালি রাখা যাবে না।", reply_keyboard=get_main_kb(uid)); return
    raw_send(m.chat.id, f"{PEM['wait']} {len(active_users)} জন ইউজারকে ব্রডকাস্ট পাঠানো হচ্ছে...", reply_keyboard=get_main_kb(uid))
    threading.Thread(target=do_broadcast, args=(content, m.chat.id)).start()

def do_broadcast(text, chat_id):
    sent = 0; failed = 0; blocked = 0
    users = list(active_users); total = len(users)
    for i, u in enumerate(users):
        try:
            bot.send_message(u, f"{PEM['bell']} {text}", parse_mode='HTML')
            sent += 1
        except telebot.apihelper.ApiTelegramException as e:
            ed = str(e).lower()
            if any(s in ed for s in ["blocked", "deactivated", "chat not found", "kicked", "restricted"]):
                blocked += 1
            else: failed += 1
        except: failed += 1
        if (i + 1) % 25 == 0: time.sleep(1.5)
        elif i % 5 == 0: time.sleep(0.2)
    raw_send(chat_id, f"{PEM['ok']} <b>ব্রডকাস্ট সম্পন্ন হয়েছে!</b>\n\n✓ পাঠানো হয়েছে: {sent}\n✧ ব্যর্থ: {failed}\n🚫 ব্লকড/নিষ্ক্রিয়: {blocked}\n👥 মোট: {total}")

# --- Run All Scripts ---
def run_all_scripts(m):
    uid = m.from_user.id; chat_id = m.chat.id
    if uid not in admin_ids: return
    raw_send(chat_id, f"{PEM['wait']} সব স্ক্রিপ্ট চালু করা হচ্ছে...", reply_keyboard=get_main_kb(uid))
    threading.Thread(target=run_all_scripts_bg, args=(chat_id,)).start()

def run_all_scripts_bg(chat_id):
    started = 0; users_count = 0; skipped = 0
    snapshot = dict(user_files)
    for tuid, files in snapshot.items():
        if is_user_banned(tuid): continue
        if not files: continue
        users_count += 1
        uf = get_user_folder(tuid)
        for fn, ft in files:
            if not is_bot_running(tuid, fn):
                fp = os.path.join(uf, fn)
                if os.path.exists(fp):
                    try:
                        if ft == 'py':
                            threading.Thread(target=run_script, args=(fp, tuid, uf, fn, _FakeMsg(chat_id))).start()
                            started += 1
                        elif ft == 'js':
                            threading.Thread(target=run_js_script, args=(fp, tuid, uf, fn, _FakeMsg(chat_id))).start()
                            started += 1
                        time.sleep(0.7)
                    except: skipped += 1
                else:
                    skipped += 1
    msg = f"{PEM['ok']} চালু হয়েছে: {started}টি\n👥 ইউজার: {users_count}জন\n"
    if skipped: msg += f"{PEM['warn']} বাদ পড়েছে: {skipped}টি\n"
    raw_send(chat_id, msg)

class _FakeMsg:
    def __init__(self, chat_id):
        self.chat = type('C', (), {'id': chat_id})()

# --- Cleanup ---
def cleanup():
    logger.warning("বট বন্ধ হচ্ছে...")
    for k in list(bot_scripts.keys()):
        if k in bot_scripts: kill_process_tree(bot_scripts[k])
atexit.register(cleanup)

# --- Main ---
if __name__ == '__main__':
    logger.info("=" * 40 + f"\n🤖 বট চালু হচ্ছে...\n🔑 ওনার: {OWNER_ID}\n🛡️ অ্যাডমিন: {admin_ids}\n☁️ Firebase: {firebase_enabled}\n" + "=" * 40)
    keep_alive()
    logger.info("🚀 পোলিং শুরু হয়েছে...")
    while True:
        try:
            bot.infinity_polling(logger_level=logging.INFO, timeout=60, long_polling_timeout=30)
        except requests.exceptions.ReadTimeout:
            logger.warning("ReadTimeout হয়েছে। ৫ সেকেন্ড অপেক্ষা..."); time.sleep(5)
        except requests.exceptions.ConnectionError as ce:
            logger.error(f"ConnError: {ce}। ১৫ সেকেন্ড অপেক্ষা..."); time.sleep(15)
        except Exception as e:
            logger.critical(f"💥 পোলিং এরর: {e}", exc_info=True); time.sleep(30)
        finally:
            time.sleep(1)
