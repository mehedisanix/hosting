import telebot
import subprocess
import os
import signal
import zipfile
import tempfile
import shutil
import ast
import math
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
TOKEN = '9278527704:AAEeOJ1uSJ2muk7g_gP8kpoa9loyYD3X2uE'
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
admin_delete_picker_map = {}

# --- Referral, Subscription Pricing & Redeem Codes Config ---
user_points = {}
referral_counts = {}
referred_by = {}
referral_reward_points = 10
redeem_min_points = 30
subscription_plans = {
    7: 30,
    15: 60,
    30: 110,
}
redeem_codes = {}

# --- Firebase State ---
firestore_db = None
firebase_enabled = False
FIREBASE_LOCK = threading.Lock()
DB_LOCK = threading.Lock()
context_ref_cache = {}

# --- Logging ---
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Premium Unicode Symbols (No normal emojis) ---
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
    "run": '▸',
    "stop": '■',
    "lock": '⚿',
    "ban": '⊘',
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
        logger.warning(f"Firebase Firestore চালু করা যায়নি: {e}")

def sync_config_to_firebase():
    if not firebase_enabled or firestore_db is None:
        return
    with FIREBASE_LOCK:
        try:
            firestore_db.collection("marco_host").document("config").set({
                "referral_reward_points": referral_reward_points,
                "redeem_min_points": redeem_min_points,
                "subscription_plans": {str(k): int(v) for k, v in subscription_plans.items()},
                "redeem_codes": redeem_codes,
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
    global referral_reward_points, redeem_min_points, subscription_plans, redeem_codes, bot_locked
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
            if isinstance(cfg.get("redeem_codes"), dict):
                redeem_codes.update(cfg["redeem_codes"])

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

# --- 3-Stage Automatic Security Scanner ---
DANGEROUS_CODE_RULES = [
    ("টোকেন / সিক্রেট চুরির প্যাটার্ন", re.compile(r'(?i)(token[_\s-]?grab|grabber|exfil|stealer|sendDocument.*token|tokens_\d{8}_\d{6}|discord\.com/api/webhooks)')),
    ("ক্রেডেনশিয়াল হার্ভেস্টার রেজেক্স", re.compile(r'(?i)(AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|gh[pousr]_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,})')),
    ("OS কমান্ড / শেল এক্সিকিউশন", re.compile(r'(?i)\b(os\.system|os\.popen|subprocess\.(Popen|run|call|check_output|check_call)|child_process\.(exec|execSync|spawn|spawnSync)|shell\s*=\s*True)\b')),
    ("ডায়নামিক কোড এক্সিকিউশন / Eval", re.compile(r'(?i)\b(eval|exec|compile|__import__|Function)\s*\(')),
    ("র সকেট / রিভার্স শেল / পোর্ট স্ক্যান", re.compile(r'(?i)\b(socket\.socket|pty\.spawn|/bin/sh|/bin/bash|nc\s+-e|reverse[_\s-]?shell|bind_shell)\b')),
    ("সিস্টেম / রুট / হোস্ট বট ফাইল এক্সেস", re.compile(r'(/etc/passwd|/etc/shadow|/root/|/proc/|/var/lib/|bot_data\.db|hosting-ffd9b|shutil\.rmtree\s*\(\s*[\'"][/\\.\w])')),
    ("অবফাসকেটেড পেলোড / Base64 Exec", re.compile(r'(?i)(base64\.(b64decode|decode)|codecs\.decode\([^)]*rot_?13|fromCharCode|atob\s*\(|marshal\.loads|pickle\.loads)')),
]

DANGEROUS_PY_CALLS = {
    "eval", "exec", "compile", "__import__",
    "system", "popen", "spawnl", "spawnle", "spawnlp", "spawnlpe",
    "spawnv", "spawnve", "spawnvp", "spawnvpe",
    "fork", "forkpty", "kill", "killpg"
}

DANGEROUS_PY_ATTR_CALLS = {
    ("os", "system"), ("os", "popen"), ("os", "kill"), ("os", "killpg"),
    ("subprocess", "Popen"), ("subprocess", "run"), ("subprocess", "call"),
    ("subprocess", "check_output"), ("subprocess", "check_call"),
    ("shutil", "rmtree"), ("ctypes", "CDLL"), ("ctypes", "WinDLL"),
    ("pickle", "loads"), ("marshal", "loads"), ("base64", "b64decode"),
}

BLOCKED_ARCHIVE_EXTS = {
    ".exe", ".dll", ".so", ".dylib", ".bat", ".cmd", ".com", ".scr",
    ".msi", ".apk", ".deb", ".rpm", ".bin", ".elf", ".iso", ".sh", ".ps1", ".vbs"
}

def _shannon_entropy(s: str) -> float:
    if not s:
        return 0.0
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    length = len(s)
    return -sum((c / length) * math.log2(c / length) for c in freq.values())

def _stage1_structure_and_entropy_check(file_path: str, extra_dir: str = None):
    findings = []
    targets = []

    if file_path and os.path.isfile(file_path):
        ext = os.path.splitext(file_path)[1].lower()
        if ext in BLOCKED_ARCHIVE_EXTS:
            findings.append(f"[Stage-1] নিষিদ্ধ বাইনারি/স্ক্রিপ্ট ফাইল: {os.path.basename(file_path)}")
        else:
            targets.append(file_path)

    if extra_dir and os.path.isdir(extra_dir):
        for root, dirs, files in os.walk(extra_dir):
            dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "__pycache__", "venv", ".venv"}]
            for fn in files:
                fp = os.path.join(root, fn)
                if os.path.islink(fp):
                    findings.append(f"[Stage-1] Symlink ফাইল অনুমোদিত নয়: {fn}")
                    continue
                ext = os.path.splitext(fn)[1].lower()
                if ext in BLOCKED_ARCHIVE_EXTS:
                    findings.append(f"[Stage-1] নিষিদ্ধ ফাইল টাইপ: {fn}")
                else:
                    targets.append(fp)

    for fp in targets:
        try:
            if os.path.getsize(fp) > 5 * 1024 * 1024:
                findings.append(f"[Stage-1] অস্বাভাবিক বড় ফাইল (>5MB): {os.path.basename(fp)}")
                continue
            with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            for token in re.findall(r"[A-Za-z0-9+/=_-]{90,}", content):
                if _shannon_entropy(token) > 4.9:
                    findings.append(f"[Stage-1] উচ্চ এন্ট্রপি অবফাসকেটেড স্ট্রিং ({os.path.basename(fp)})")
                    break
        except Exception as e:
            findings.append(f"[Stage-1] রিড ত্রুটি ({os.path.basename(fp)}): {e}")

    return findings

def _stage2_pattern_and_ast_check(file_path: str, extra_dir: str = None):
    findings = []
    targets = []
    if file_path and os.path.isfile(file_path):
        targets.append(file_path)
    if extra_dir and os.path.isdir(extra_dir):
        for root, dirs, files in os.walk(extra_dir):
            dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "__pycache__", "venv", ".venv"}]
            for fn in files:
                fp = os.path.join(root, fn)
                if os.path.splitext(fn)[1].lower() not in BLOCKED_ARCHIVE_EXTS:
                    targets.append(fp)

    for fp in targets:
        try:
            with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            bname = os.path.basename(fp)
            for title, pat in DANGEROUS_CODE_RULES:
                if pat.search(content):
                    findings.append(f"[Stage-2] {title} ({bname})")

            if fp.endswith(".py"):
                try:
                    tree = ast.parse(content, filename=bname)
                    for node in ast.walk(tree):
                        if isinstance(node, ast.Call):
                            if isinstance(node.func, ast.Name) and node.func.id in DANGEROUS_PY_CALLS:
                                findings.append(f"[Stage-2] বিপজ্জনক ফাংশন কল `{node.func.id}()` ({bname})")
                            elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                                pair = (node.func.value.id, node.func.attr)
                                if pair in DANGEROUS_PY_ATTR_CALLS:
                                    findings.append(f"[Stage-2] বিপজ্জনক মডিউল কল `{pair[0]}.{pair[1]}()` ({bname})")
                        elif isinstance(node, ast.Import):
                            for alias in node.names:
                                if alias.name in {"ctypes", "pty", "telnetlib"}:
                                    findings.append(f"[Stage-2] ঝুঁকিপূর্ণ মডিউল ইমপোর্ট `{alias.name}` ({bname})")
                except SyntaxError:
                    pass
        except Exception as e:
            logger.error(f"stage2 err on {fp}: {e}")

    return findings

def _stage3_isolated_syntax_check(file_path: str, ft: str):
    findings = []
    if not file_path or not os.path.isfile(file_path):
        return findings
    bname = os.path.basename(file_path)
    try:
        if ft == "py":
            res = subprocess.run(
                [sys.executable, "-m", "py_compile", file_path],
                capture_output=True, text=True, timeout=8, encoding="utf-8", errors="ignore"
            )
            if res.returncode != 0:
                findings.append(f"[Stage-3] Python সিনট্যাক্স/কম্পাইল ত্রুটি ({bname}): {(res.stderr or res.stdout)[:180]}")
        elif ft == "js":
            res = subprocess.run(
                ["node", "--check", file_path],
                capture_output=True, text=True, timeout=8, encoding="utf-8", errors="ignore"
            )
            if res.returncode != 0 and "not found" not in (res.stderr or "").lower():
                findings.append(f"[Stage-3] JS সিনট্যাক্স ত্রুটি ({bname}): {(res.stderr or res.stdout)[:180]}")
    except Exception as e:
        logger.warning(f"stage3 check skip/err ({bname}): {e}")
    return findings

def run_three_stage_security_scan(file_path: str, ft: str = "py", extra_dir: str = None):
    s1 = _stage1_structure_and_entropy_check(file_path, extra_dir=extra_dir)
    s2 = _stage2_pattern_and_ast_check(file_path, extra_dir=extra_dir)
    s3 = _stage3_isolated_syntax_check(file_path, ft)

    combined = s1 + s2 + s3
    seen = set()
    unique = []
    for item in combined:
        if item not in seen:
            seen.add(item)
            unique.append(item)

    report = {
        "stage1_ok": len(s1) == 0,
        "stage2_ok": len(s2) == 0,
        "stage3_ok": len(s3) == 0,
        "threats": unique,
    }
    return unique, report

def auto_reject_malicious_upload(uid, username, first_name, fn, ft, file_path, threats, message, scan_report=None):
    stop_script_if_running(uid, fn)
    try:
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
    except Exception as e:
        logger.error(f"auto_reject remove err: {e}")
    remove_user_file_db(uid, fn)

    reason_text = "\n".join(f"{PEM['pin']} {t}" for t in threats[:8])
    stages_summary = ""
    if scan_report:
        stages_summary = (
            f"\n{PEM['run']} Stage-1 (কাঠামো ও এন্ট্রপি): {'✓ পাস' if scan_report.get('stage1_ok') else '✕ ফ্ল্যাগড'}\n"
            f"{PEM['run']} Stage-2 (AST ও বিপজ্জনক কোড): {'✓ পাস' if scan_report.get('stage2_ok') else '✕ ফ্ল্যাগড'}\n"
            f"{PEM['run']} Stage-3 (আইসোলেটেড সিনট্যাক্স): {'✓ পাস' if scan_report.get('stage3_ok') else '✕ ফ্ল্যাগড'}\n"
        )

    user_msg = (
        f"{PEM['no']} <b>অটো-রিজেক্ট: ক্ষতিকর বা অনিরাপদ কোড শনাক্ত হয়েছে</b>\n\n"
        f"{PEM['file']} ফাইল: <code>{fn}</code> ({ft.upper()})"
        f"{stages_summary}\n"
        f"{PEM['warn']} পাওয়া ঝুঁকিসমূহ:\n{reason_text}\n\n"
        f"বট ও সার্ভার সুরক্ষার স্বার্থে ফাইলটি স্বয়ংক্রিয়ভাবে ব্লক ও মুছে ফেলা হয়েছে।"
    )
    raw_send(message.chat.id, user_msg, reply_keyboard=get_main_kb(uid))

    admin_alert = (
        f"{PEM['warn']} <b>৩-ধাপ স্ক্যানে ক্ষতিকর ফাইল অটো-রিজেক্ট করা হয়েছে</b>\n\n"
        f"{PEM['user']} ইউজার: <b>{first_name}</b> (@{username or 'নেই'}) | <code>{uid}</code>\n"
        f"{PEM['file']} ফাইল: <code>{fn}</code> ({ft.upper()})\n"
        f"{PEM['warn']} শনাক্তকৃত ঝুঁকি:\n{reason_text}"
    )
    for admin in set([int(ADMIN_ID)] + list(admin_ids)):
        try:
            raw_send(admin, admin_alert)
            if file_path and os.path.exists(file_path):
                with open(file_path, 'rb') as f:
                    bot.send_document(admin, f, caption=f"{PEM['file']} অটো-রিজেক্টেড ফাইল ({uid}): {fn}")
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

def rbtn(text, emoji_id=None, style=None):
    b = {"text": text}
    if emoji_id: b["icon_custom_emoji_id"] = emoji_id
    if style: b["style"] = style
    return b

# --- Consistent Reply Keyboards ---
def get_main_kb(user_id):
    kb = [
        [rbtn("⏍ My Account", "6111799373434197692", "primary"),
         rbtn("⎒ Refar And Earn", "5352721946054268944", "success")],
        [rbtn("⎘ Upload File", "5352721946054268944", "primary"),
         rbtn("⎅ Check Files", "6188447235244562676", "primary")],
        [rbtn("⎅ Buy Premium plan", "6111799373434197692", "success"),
         rbtn("⛃ Redden Code", "6186175669991379791", "primary")],
        [rbtn("⍞ Bot Speed", "5352597830089347330", "primary"),
         rbtn("⎔ Bot Status", "5353032893096567467", "success")],
        [rbtn("⍚ Official Channel", "5352597830089347330", "primary"),
         rbtn("⏧Support Care", "5337302974806922068", "primary")]
    ]
    if user_id in admin_ids:
        kb.append([rbtn("♛ Admin Panel", "6183661284467152997", "danger")])
    return kb

def get_admin_panel_kb():
    return [
        [rbtn("⍟ Set Refer Bonus", "6111799373434197692", "success"),
         rbtn("⍟ Set Redeem Min", "6111799373434197692", "success")],
        [rbtn("⍟ Set Plan Price", "6111799373434197692", "primary"),
         rbtn("⛃ Create Redeem Code", "6186175669991379791", "success")],
        [rbtn("⌘ View Prices & Ref", "6188447235244562676", "primary"),
         rbtn("⊕ Add Sub", "6188038822509418008", "success")],
        [rbtn("⊖ Remove Sub", "6188343249791358585", "danger"),
         rbtn("⊕ Give Points", "6188038822509418008", "success")],
        [rbtn("⏍ Premium List", "6111799373434197692", "primary"),
         rbtn("⊘ Ban User", "6311965254817423602", "danger")],
        [rbtn("✓ Unban User", "6111726981760423576", "success"),
         rbtn("⎙ All Hosted Files", "6188447235244562676", "primary")],
        [rbtn("⊖ Delete User File", "6188343249791358585", "danger"),
         rbtn("⌬ User Info", "5353032893096567467", "primary")],
        [rbtn("⌁ Send DM", "5337302974806922068", "primary"),
         rbtn("⎔ Statistics", "5353032893096567467", "success")],
        [rbtn("◈ Broadcast", "5337302974806922068", "success"),
         rbtn("⚿ Lock Bot", "6311965254817423602", "danger")],
        [rbtn("▸ Running All Code", "5352597830089347330", "success"),
         rbtn("⏳ Pending Queue", "6186175669991379791", "primary")],
        [rbtn("⊕ Add Admin", "6188038822509418008", "success"),
         rbtn("⊖ Remove Admin", "6188343249791358585", "danger")],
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
    global referral_reward_points, redeem_min_points, subscription_plans, redeem_codes, bot_locked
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
            elif k == "redeem_codes":
                try:
                    raw_c = json.loads(v)
                    if isinstance(raw_c, dict):
                        redeem_codes.update(raw_c)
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
        pid = getattr(p, 'pid', None) if p else None
        if pid:
            try:
                parent = psutil.Process(pid)
                procs = parent.children(recursive=True) + [parent]
            except psutil.NoSuchProcess:
                procs = []

            if os.name != 'nt':
                try:
                    os.killpg(os.getpgid(pid), signal.SIGTERM)
                except Exception:
                    pass
            else:
                for prc in procs:
                    try: prc.terminate()
                    except Exception: pass

            gone, alive = psutil.wait_procs(procs, timeout=1.5)
            for prc in alive:
                try: prc.kill()
                except Exception: pass

            if os.name != 'nt':
                try:
                    os.killpg(os.getpgid(pid), signal.SIGKILL)
                except Exception:
                    pass

            psutil.wait_procs(alive, timeout=1)
    except Exception as e:
        logger.error(f"kill err: {e}")

def stop_script_if_running(owner, fn):
    key = f"{owner}_{fn}"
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
            f"{PEM['ok']} <b>নতুন রেফারেল সফল হয়েছে</b>\n"
            f"{PEM['money']} আপনি <b>+{referral_reward_points}</b> পয়েন্ট পেয়েছেন\n"
            f"{PEM['pin']} মোট পয়েন্ট: <b>{user_points.get(ref_uid, 0)}</b>",
            parse_mode='HTML'
        )
    except Exception:
        pass

def build_account_text(user_id, first_name="", username=""):
    now = datetime.now()
    if user_id == OWNER_ID:
        role_txt = f"{PEM['crown']} ওনার"
    elif user_id in admin_ids:
        role_txt = f"{PEM['admin']} অ্যাডমিন"
    elif user_id in user_subscriptions and user_subscriptions[user_id].get('expiry', datetime.min) > now:
        dl = (user_subscriptions[user_id]['expiry'] - now).days
        role_txt = f"{PEM['check']} প্রিমিয়াম ({dl} দিন বাকি)"
    else:
        role_txt = f"{PEM['user']} ফ্রি ইউজার"

    files = user_files.get(user_id, [])
    running_cnt = sum(1 for fn, _ in files if is_bot_running(user_id, fn))
    lim = get_user_file_limit(user_id)
    lim_s = "আনলিমিটেড" if lim == float('inf') else str(lim)
    pts = user_points.get(user_id, 0)
    rcnt = referral_counts.get(user_id, 0)

    return (
        f"{PEM['user']} <b>আমার অ্যাকাউন্ট তথ্য</b>\n\n"
        f"{PEM['pin']} নাম: <b>{first_name or 'ইউজার'}</b>\n"
        f"{PEM['pin']} ইউজারনেম: @{username or 'সেট করা নেই'}\n"
        f"{PEM['pin']} ইউজার আইডি: <code>{user_id}</code>\n"
        f"{PEM['crown']} স্ট্যাটাস: {role_txt}\n\n"
        f"{PEM['money']} বর্তমান পয়েন্ট: <b>{pts}</b>\n"
        f"{PEM['join']} মোট রেফার করেছেন: <b>{rcnt}</b> জন\n"
        f"{PEM['file']} হোস্ট করা ফাইল: <b>{len(files)} / {lim_s}</b> (চালু: <b>{running_cnt}</b>টি)"
    )

def build_refer_and_earn_text(user_id):
    me_bot = bot.get_me()
    ref_link = f"https://t.me/{me_bot.username}?start=ref_{user_id}"
    pts = user_points.get(user_id, 0)
    rcnt = referral_counts.get(user_id, 0)
    return (
        f"{PEM['join']} <b>রেফার ও আয় করুন</b>\n\n"
        f"{PEM['money']} প্রতি সফল রেফারে বোনাস: <b>+{referral_reward_points}</b> পয়েন্ট\n"
        f"{PEM['pin']} সর্বনিম্ন রিডিম পয়েন্ট: <b>{redeem_min_points}</b> পয়েন্ট\n"
        f"{PEM['user']} মোট রেফার: <b>{rcnt}</b> জন\n"
        f"{PEM['money']} আপনার পয়েন্ট: <b>{pts}</b>\n\n"
        f"{PEM['msg']} <b>আপনার রেফারেল লিংক:</b>\n<code>{ref_link}</code>\n\n"
        f"{PEM['pin']} লিংকটি বন্ধুদের সাথে শেয়ার করুন এবং পয়েন্ট জমিয়ে প্রিমিয়াম প্ল্যান নিন।"
    )

def build_bot_speed_text():
    t0 = time.perf_counter()
    try:
        requests.get(f"https://api.telegram.org/bot{TOKEN}/getMe", timeout=10)
    except Exception:
        pass
    ping_ms = (time.perf_counter() - t0) * 1000
    speed_label = "অসাধারণ (Super Fast)" if ping_ms < 250 else ("দ্রুত (Fast)" if ping_ms < 600 else "স্বাভাবিক (Normal)")
    return (
        f"{PEM['rocket']} <b>বট স্পিড টেস্ট</b>\n\n"
        f"{PEM['run']} API রেসপন্স টাইম: <b>{ping_ms:.1f} ms</b>\n"
        f"{PEM['run']} স্পিড স্ট্যাটাস: <b>{speed_label}</b>\n"
        f"{PEM['run']} পোলিং ও প্রসেস: <b>সক্রিয়</b>"
    )

def build_bot_status_text(uid):
    total_users = len(active_users)
    total_files = sum(len(f) for f in user_files.values())
    running = 0
    for k, v in list(bot_scripts.items()):
        owner, _ = k.split('_', 1)
        if is_bot_running(int(owner), v['file_name']):
            running += 1
    cpu_pct = psutil.cpu_percent(interval=0.1)
    ram_pct = psutil.virtual_memory().percent
    return (
        f"{PEM['admin']} <b>বট স্ট্যাটাস</b>\n\n"
        f"{PEM['run']} বট অবস্থা: <b>{'লকড (Locked)' if bot_locked else 'অনলাইন ও চালু (Online)'}</b>\n"
        f"{PEM['run']} চালু থাকা স্ক্রিপ্ট: <b>{running}টি</b> (মোট ফাইল: <b>{total_files}টি</b>)\n"
        f"{PEM['run']} মোট ইউজার: <b>{total_users}জন</b>\n"
        f"{PEM['run']} CPU ব্যবহার: <b>{cpu_pct}%</b> | RAM: <b>{ram_pct}%</b>\n"
        f"{PEM['run']} ৩-ধাপ অটো-স্ক্যান: <b>সক্রিয় (3-Stage Shield)</b>"
    )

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
        bot.reply_to(msg, f"{PEM['gear']} `{pkg}` ইনস্টল করা হচ্ছে...", parse_mode='Markdown')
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
        bot.reply_to(msg, f"{PEM['gear']} npm `{mod}` ইনস্টল করা হচ্ছে...")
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

def _popen_kwargs(folder, lf=None):
    kw = {
        "cwd": folder,
        "encoding": "utf-8",
        "errors": "ignore",
    }
    if lf is not None:
        kw["stdout"] = lf
        kw["stderr"] = lf
        kw["stdin"] = subprocess.PIPE
    else:
        kw["stdout"] = subprocess.PIPE
        kw["stderr"] = subprocess.PIPE

    if os.name == 'nt':
        si = subprocess.STARTUPINFO()
        si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        si.wShowWindow = subprocess.SW_HIDE
        kw["startupinfo"] = si
        kw["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        kw["start_new_session"] = True
    return kw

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
                cp = subprocess.Popen([sys.executable, path], **_popen_kwargs(folder))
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
                if cp and cp.poll() is None:
                    kill_process_tree({'process': cp})
            except FileNotFoundError:
                bot.reply_to(msg_obj, f"{PEM['no']} Python পাওয়া যায়নি।", parse_mode='HTML'); return
            except Exception as e:
                bot.reply_to(msg_obj, f"{PEM['no']} এরর: {e}", parse_mode='HTML'); return
            finally:
                if cp and cp.poll() is None:
                    kill_process_tree({'process': cp})
        log_path = os.path.join(folder, f"{os.path.splitext(fn)[0]}.log")
        lf = None; pr = None
        try: lf = open(log_path, 'w', encoding='utf-8', errors='ignore')
        except Exception as e:
            bot.reply_to(msg_obj, f"{PEM['no']} লগ ফাইল খোলা যায়নি: {e}", parse_mode='HTML'); return
        try:
            pr = subprocess.Popen([sys.executable, path], **_popen_kwargs(folder, lf))
            bot_scripts[key] = {
                'process': pr, 'log_file': lf, 'file_name': fn,
                'chat_id': msg_obj.chat.id, 'script_owner_id': owner,
                'start_time': datetime.now(), 'user_folder': folder,
                'type': 'py', 'script_key': key
            }
            bot.reply_to(msg_obj, f"{PEM['ok']} Python স্ক্রিপ্ট '{fn}' চালু হয়েছে (PID: {pr.pid})", parse_mode='HTML')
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
                cp = subprocess.Popen(['node', path], **_popen_kwargs(folder))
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
                if cp and cp.poll() is None:
                    kill_process_tree({'process': cp})
            except FileNotFoundError:
                bot.reply_to(msg_obj, f"{PEM['no']} 'node' পাওয়া যায়নি।", parse_mode='HTML'); return
            except Exception as e:
                bot.reply_to(msg_obj, f"{PEM['no']} এরর: {e}", parse_mode='HTML'); return
            finally:
                if cp and cp.poll() is None:
                    kill_process_tree({'process': cp})
        log_path = os.path.join(folder, f"{os.path.splitext(fn)[0]}.log")
        lf = None; pr = None
        try: lf = open(log_path, 'w', encoding='utf-8', errors='ignore')
        except Exception as e:
            bot.reply_to(msg_obj, f"{PEM['no']} লগ ফাইল সমস্যা: {e}", parse_mode='HTML'); return
        try:
            pr = subprocess.Popen(['node', path], **_popen_kwargs(folder, lf))
            bot_scripts[key] = {
                'process': pr, 'log_file': lf, 'file_name': fn,
                'chat_id': msg_obj.chat.id, 'script_owner_id': owner,
                'start_time': datetime.now(), 'user_folder': folder,
                'type': 'js', 'script_key': key
            }
            bot.reply_to(msg_obj, f"{PEM['ok']} JS স্ক্রিপ্ট '{fn}' চালু হয়েছে (PID: {pr.pid})", parse_mode='HTML')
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

def open_admin_delete_file_picker(chat_id, admin_uid):
    entries = []
    for owner_id, files in sorted(user_files.items()):
        for fn, ft in sorted(files):
            entries.append((owner_id, fn, ft))
    if not entries:
        raw_send(chat_id, f"{PEM['file']} ডিলিট করার মতো কোনো হোস্ট করা ফাইল নেই।", reply_keyboard=get_admin_panel_kb())
        return

    picker = {}
    kb = []
    lines = [f"{PEM['rem']} <b>ডিলিট করার জন্য ফাইল সিলেক্ট করুন ({len(entries)}টি):</b>\n"]
    for idx, (owner_id, fn, ft) in enumerate(entries[:60], start=1):
        btn_label = f"{PEM['rem']} [{owner_id}] {fn}"
        picker[btn_label] = (owner_id, fn)
        running_mark = f"{PEM['run']} চালু" if is_bot_running(owner_id, fn) else f"{PEM['stop']} বন্ধ"
        lines.append(f"{idx}. <code>{fn}</code> (ইউজার: <code>{owner_id}</code> | {running_mark})")
        kb.append([rbtn(btn_label, "6188343249791358585", "danger")])

    admin_delete_picker_map[admin_uid] = picker
    kb.append([rbtn("🔙 Back", "6109360506319935223", "primary")])
    send_long_text(chat_id, "\n".join(lines), reply_keyboard=kb)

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
        f"<b>{PEM['pin']} সাবস্ক্রিপশন প্ল্যানসমূহ:</b>"
    ]
    for days, pts in sorted(subscription_plans.items()):
        lines.append(f"{PEM['run']} <b>{days} দিন</b> — <code>{pts}</code> পয়েন্ট")
    lines.extend([
        f"\n<b>{PEM['join']} রেফারেল সিস্টেম:</b>",
        f"{PEM['run']} প্রতি সফল রেফারে বোনাস: <code>{referral_reward_points}</code> পয়েন্ট",
        f"{PEM['run']} সর্বনিম্ন রিডিম পয়েন্ট: <code>{redeem_min_points}</code> পয়েন্ট",
        f"{PEM['run']} মোট রিডিম কোড: <code>{len(redeem_codes)}</code>টি",
    ])
    return "\n".join(lines)

def build_all_hosted_files_report():
    entries = []
    for owner_id, files in sorted(user_files.items()):
        for fn, ft in sorted(files):
            folder = get_user_folder(owner_id)
            fp = os.path.join(folder, fn)
            exists = os.path.exists(fp)
            running = is_bot_running(owner_id, fn)
            status = f"{PEM['run']} চালু" if running else (f"{PEM['stop']} বন্ধ" if exists else f"{PEM['warn']} অনুপস্থিত")
            size_str = ""
            if exists:
                sz = os.path.getsize(fp)
                size_str = f" | {sz / 1024:.1f} KB" if sz >= 1024 else f" | {sz} B"
            entries.append((owner_id, fn, ft, status, size_str))

    if not entries:
        return f"{PEM['file']} <b>সব হোস্ট করা ফাইল</b>\n\nকোনো হোস্ট করা ফাইল পাওয়া যায়নি।"

    lines = [f"{PEM['admin']} <b>সব হোস্ট করা ফাইল ({len(entries)}টি)</b>\n"]
    current_owner = None
    for owner_id, fn, ft, status, size_str in entries:
        if owner_id != current_owner:
            current_owner = owner_id
            lines.append(f"\n{PEM['user']} ইউজার ID: <code>{owner_id}</code>")
        lines.append(f"  {PEM['run']} <code>{fn}</code> ({ft.upper()}{size_str}) — {status}")
    return "\n".join(lines)

def build_pending_queue_report():
    if not pending_approvals:
        return f"{PEM['wait']} <b>অপেক্ষমাণ অ্যাপ্রুভাল তালিকা</b>\n\nবর্তমানে কোনো পেন্ডিং রিকোয়েস্ট নেই।"
    lines = [f"{PEM['wait']} <b>অপেক্ষমাণ অ্যাপ্রুভাল তালিকা ({len(pending_approvals)}টি)</b>\n"]
    for aid, ap in pending_approvals.items():
        uname = f"@{ap['username']}" if ap.get('username') else "নেই"
        lines.append(
            f"{PEM['run']} ID: <code>{aid}</code> | ফাইল: <code>{ap['file_name']}</code> ({ap['file_type'].upper()})\n"
            f"  ইউজার: <code>{ap['user_id']}</code> ({uname})\n"
            f"  কমান্ড: <code>approve {aid}</code> / <code>reject {aid}</code>"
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
        lines.append(f"{PEM['run']} <code>{uid}</code> — মেয়াদ শেষ: <b>{exp_s}</b> ({dl} দিন বাকি)")
    return "\n".join(lines)

def build_banned_users_report():
    if not banned_users:
        return f"{PEM['ban']} <b>ব্যানকৃত ইউজার তালিকা</b>\n\nকোনো ব্যানকৃত ইউজার নেই।"
    lines = [f"{PEM['ban']} <b>ব্যানকৃত ইউজার তালিকা ({len(banned_users)}জন)</b>\n"]
    for uid, info in sorted(banned_users.items()):
        lines.append(
            f"{PEM['run']} <code>{uid}</code> — কারণ: {info.get('reason', 'নেই')}\n"
            f"  সময়: {info.get('banned_at', 'নেই')}"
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
        f"{PEM['user']} <b>ইউজার তথ্য: <code>{target_uid}</code></b>\n",
        f"{PEM['run']} ভূমিকা: {'ওনার' if is_own else ('অ্যাডমিন' if is_adm else 'ইউজার')}",
        f"{PEM['run']} অবস্থা: {'ব্যানকৃত' if is_ban else 'সক্রিয়'}",
        f"{PEM['run']} প্ল্যান: {sub_str}",
        f"{PEM['run']} পয়েন্ট: <code>{user_points.get(target_uid, 0)}</code> | রেফার: <code>{referral_counts.get(target_uid, 0)}</code>",
        f"{PEM['run']} ফাইল: {len(files)} / {get_user_file_limit(target_uid)} (চালু: {running_cnt}টি)"
    ]
    if is_ban:
        lines.append(f"{PEM['run']} ব্যানের কারণ: {banned_users[target_uid].get('reason', 'নেই')}")
    if files:
        lines.append(f"\n<b>{PEM['file']} হোস্ট করা ফাইলসমূহ:</b>")
        for fn, ft in files:
            st = PEM['run'] if is_bot_running(target_uid, fn) else PEM['stop']
            lines.append(f"  {st} <code>{fn}</code> ({ft.upper()})")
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

# --- Interactive Prompt Step Handlers ---
def step_set_refer_bonus(m):
    global referral_reward_points
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit() or int(txt) < 0:
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে সঠিক পয়েন্ট সংখ্যা লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_set_refer_bonus); return
    referral_reward_points = int(txt)
    save_setting_db("referral_reward_points", str(referral_reward_points))
    raw_send(m.chat.id, f"{PEM['ok']} রেফার বোনাস <b>{referral_reward_points}</b> পয়েন্ট সেট করা হয়েছে।", reply_keyboard=get_admin_panel_kb())

def step_set_redeem_min(m):
    global redeem_min_points
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit() or int(txt) <= 0:
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে ০-এর বড় একটি সংখ্যা লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_set_redeem_min); return
    redeem_min_points = int(txt)
    save_setting_db("redeem_min_points", str(redeem_min_points))
    raw_send(m.chat.id, f"{PEM['ok']} সর্বনিম্ন রিডিম পয়েন্ট <b>{redeem_min_points}</b> সেট করা হয়েছে।", reply_keyboard=get_admin_panel_kb())

def step_set_plan_days(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit() or int(txt) <= 0:
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে কত দিনের প্ল্যান সেট করতে চান তা সংখ্যায় লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_set_plan_days); return
    days_val = int(txt)
    msg = bot.reply_to(m, f"{PEM['money']} <b>{days_val} দিন</b> প্ল্যানের জন্য কত পয়েন্ট সেট করতে চান অনুগ্রহ করে লিখুন:", parse_mode='HTML')
    bot.register_next_step_handler(msg, lambda m2: step_set_plan_price_value(m2, days_val))

def step_set_plan_price_value(m, days_val):
    global subscription_plans
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit() or int(txt) <= 0:
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে সঠিক পয়েন্ট সংখ্যা লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, lambda m2: step_set_plan_price_value(m2, days_val)); return
    pts_val = int(txt)
    subscription_plans[days_val] = pts_val
    subscription_plans = dict(sorted(subscription_plans.items()))
    save_setting_db("subscription_plans", json.dumps(subscription_plans))
    raw_send(m.chat.id, f"{PEM['ok']} <b>{days_val} দিন</b> প্ল্যানের প্রাইজ <b>{pts_val}</b> পয়েন্ট সেট করা হয়েছে।", reply_keyboard=get_admin_panel_kb())

def step_create_redeem_code_type(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip().lower()
    if txt == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if txt not in ("points", "days"):
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে <code>points</code> অথবা <code>days</code> লিখুন (বাতিল করতে /cancel):", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_create_redeem_code_type); return
    msg = bot.reply_to(m, f"{PEM['money']} কোডে কত {'পয়েন্ট' if txt == 'points' else 'দিন'} দিতে চান অনুগ্রহ করে সংখ্যা লিখুন:", parse_mode='HTML')
    bot.register_next_step_handler(msg, lambda m2: step_create_redeem_code_val(m2, txt))

def step_create_redeem_code_val(m, ctype):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit() or int(txt) <= 0:
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে সঠিক সংখ্যা লিখুন (বাতিল করতে /cancel):", parse_mode='HTML')
        bot.register_next_step_handler(msg, lambda m2: step_create_redeem_code_val(m2, ctype)); return
    val = int(txt)
    code_str = f"MARCO-{str(uuid.uuid4())[:6].upper()}"
    redeem_codes[code_str] = {"type": ctype, "value": val, "used_by": None}
    save_setting_db("redeem_codes", json.dumps(redeem_codes))
    unit = "পয়েন্ট" if ctype == "points" else "দিন প্রিমিয়াম"
    raw_send(
        m.chat.id,
        f"{PEM['ok']} <b>নতুন রিডিম কোড তৈরি হয়েছে</b>\n\n"
        f"{PEM['key']} কোড: <code>{code_str}</code>\n"
        f"{PEM['money']} মান: <b>{val} {unit}</b>",
        reply_keyboard=get_admin_panel_kb()
    )

def step_user_redeem_code_input(m):
    uid = m.from_user.id
    code_str = (m.text or "").strip().upper()
    if code_str.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_main_kb(uid)); return
    info = redeem_codes.get(code_str)
    if not info:
        raw_send(m.chat.id, f"{PEM['no']} কোডটি সঠিক নয় বা পাওয়া যায়নি।", reply_keyboard=get_main_kb(uid)); return
    if info.get("used_by") is not None:
        raw_send(m.chat.id, f"{PEM['warn']} এই কোডটি ইতিমধ্যে ব্যবহৃত হয়েছে।", reply_keyboard=get_main_kb(uid)); return

    info["used_by"] = uid
    save_setting_db("redeem_codes", json.dumps(redeem_codes))
    ctype = info.get("type")
    val = int(info.get("value", 0))
    if ctype == "points":
        new_p = add_user_points_db(uid, val)
        raw_send(m.chat.id, f"{PEM['ok']} কোড রিডিম সফল। আপনার অ্যাকাউন্টে <b>+{val}</b> পয়েন্ট যোগ হয়েছে (মোট: <b>{new_p}</b>)।", reply_keyboard=get_main_kb(uid))
    else:
        ce = user_subscriptions.get(uid, {}).get('expiry')
        start = datetime.now()
        if ce and ce > start: start = ce
        ne = start + timedelta(days=val)
        save_subscription(uid, ne)
        raw_send(m.chat.id, f"{PEM['ok']} কোড রিডিম সফল। আপনার অ্যাকাউন্টে <b>{val} দিন</b> প্রিমিয়াম যুক্ত হয়েছে (মেয়াদ শেষ: <b>{ne:%Y-%m-%d}</b>)।", reply_keyboard=get_main_kb(uid))

def step_add_sub_uid(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit() or int(txt) <= 0:
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে ইউজার আইডি লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_add_sub_uid); return
    target_u = int(txt)
    msg = bot.reply_to(m, f"{PEM['pin']} ইউজার <code>{target_u}</code>-কে কত দিনের সাবস্ক্রিপশন দিতে চান অনুগ্রহ করে লিখুন:", parse_mode='HTML')
    bot.register_next_step_handler(msg, lambda m2: step_add_sub_days(m2, target_u))

def step_add_sub_days(m, target_u):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit() or int(txt) <= 0:
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে দিন সংখ্যা লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, lambda m2: step_add_sub_days(m2, target_u)); return
    days = int(txt)
    ce = user_subscriptions.get(target_u, {}).get('expiry')
    start = datetime.now()
    if ce and ce > start: start = ce
    ne = start + timedelta(days=days)
    save_subscription(target_u, ne)
    raw_send(m.chat.id, f"{PEM['ok']} ইউজার <code>{target_u}</code>-এর সাবস্ক্রিপশন যুক্ত হয়েছে। মেয়াদ শেষ: <b>{ne:%Y-%m-%d}</b>", reply_keyboard=get_admin_panel_kb())
    try: bot.send_message(target_u, f"{PEM['money']} আপনার প্রিমিয়াম সাবস্ক্রিপশন চালু হয়েছে। মেয়াদ শেষ: <b>{ne:%Y-%m-%d}</b>", parse_mode='HTML')
    except: pass

def step_remove_sub_uid(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit():
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে সঠিক ইউজার আইডি লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_remove_sub_uid); return
    target_u = int(txt)
    remove_subscription_db(target_u)
    raw_send(m.chat.id, f"{PEM['ok']} ইউজার <code>{target_u}</code>-এর সাবস্ক্রিপশন সরানো হয়েছে।", reply_keyboard=get_admin_panel_kb())

def step_give_pts_uid(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit():
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে ইউজার আইডি লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_give_pts_uid); return
    target_u = int(txt)
    msg = bot.reply_to(m, f"{PEM['money']} ইউজার <code>{target_u}</code>-কে কত পয়েন্ট দিতে চান অনুগ্রহ করে লিখুন:", parse_mode='HTML')
    bot.register_next_step_handler(msg, lambda m2: step_give_pts_val(m2, target_u))

def step_give_pts_val(m, target_u):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    try:
        delta = int(txt)
    except ValueError:
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে সঠিক সংখ্যা লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, lambda m2: step_give_pts_val(m2, target_u)); return
    new_p = add_user_points_db(target_u, delta)
    raw_send(m.chat.id, f"{PEM['ok']} ইউজার <code>{target_u}</code>-এর বর্তমান পয়েন্ট: <b>{new_p}</b>", reply_keyboard=get_admin_panel_kb())

def step_ban_uid(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit():
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে যে ইউজারকে ব্যান করবেন তার আইডি লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_ban_uid); return
    target_u = int(txt)
    if target_u in admin_ids:
        raw_send(m.chat.id, f"{PEM['warn']} অ্যাডমিন বা ওনারকে ব্যান করা যাবে না।", reply_keyboard=get_admin_panel_kb()); return
    msg = bot.reply_to(m, f"{PEM['pin']} ব্যানের কারণ লিখুন (ডিফল্ট কারণের জন্য <code>-</code> লিখুন):", parse_mode='HTML')
    bot.register_next_step_handler(msg, lambda m2: step_ban_reason(m2, target_u))

def step_ban_reason(m, target_u):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    reason = "অ্যাডমিন কর্তৃক ব্যানকৃত" if txt in ("", "-") else txt
    ban_user_db(target_u, reason)
    stopped = stop_user_running_scripts(target_u)
    raw_send(m.chat.id, f"{PEM['ok']} ইউজার <code>{target_u}</code> ব্যান করা হয়েছে। কারণ: {reason} | বন্ধ হওয়া বট: {stopped}টি", reply_keyboard=get_admin_panel_kb())
    try: bot.send_message(target_u, f"{PEM['ban']} <b>আপনাকে ব্যান করা হয়েছে</b>\nকারণ: {reason}", parse_mode='HTML')
    except: pass

def step_unban_uid(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit():
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে ইউজার আইডি লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_unban_uid); return
    target_u = int(txt)
    if unban_user_db(target_u):
        raw_send(m.chat.id, f"{PEM['ok']} ইউজার <code>{target_u}</code> আনব্যান করা হয়েছে।", reply_keyboard=get_admin_panel_kb())
    else:
        raw_send(m.chat.id, f"{PEM['warn']} ইউজার <code>{target_u}</code> ব্যান অবস্থায় নেই।", reply_keyboard=get_admin_panel_kb())

def step_user_info_uid(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit():
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে ইউজার আইডি লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_user_info_uid); return
    send_long_text(m.chat.id, build_user_info_report(int(txt)), reply_keyboard=get_admin_panel_kb())

def step_dm_uid(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit():
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে ইউজার আইডি লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_dm_uid); return
    target_u = int(txt)
    msg = bot.reply_to(m, f"{PEM['msg']} ইউজার <code>{target_u}</code>-কে কী মেসেজ পাঠাতে চান অনুগ্রহ করে লিখুন:", parse_mode='HTML')
    bot.register_next_step_handler(msg, lambda m2: step_dm_body(m2, target_u))

def step_dm_body(m, target_u):
    uid = m.from_user.id
    if uid not in admin_ids: return
    body = (m.text or "").strip()
    if body.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    try:
        bot.send_message(target_u, f"{PEM['msg']} <b>অ্যাডমিনের মেসেজ:</b>\n\n{body}", parse_mode='HTML')
        raw_send(m.chat.id, f"{PEM['ok']} মেসেজ পাঠানো হয়েছে।", reply_keyboard=get_admin_panel_kb())
    except Exception as e:
        raw_send(m.chat.id, f"{PEM['no']} পাঠানো যায়নি: {e}", reply_keyboard=get_admin_panel_kb())

def step_add_admin_uid(m):
    uid = m.from_user.id
    if uid != OWNER_ID: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit():
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে ইউজার আইডি লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_add_admin_uid); return
    nid = int(txt)
    add_admin_db(nid)
    raw_send(m.chat.id, f"{PEM['ok']} <code>{nid}</code>-কে অ্যাডমিন করা হয়েছে।", reply_keyboard=get_admin_panel_kb())

def step_remove_admin_uid(m):
    uid = m.from_user.id
    if uid != OWNER_ID: return
    txt = (m.text or "").strip()
    if txt.lower() == "/cancel":
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_admin_panel_kb()); return
    if not txt.isdigit():
        msg = bot.reply_to(m, f"{PEM['warn']} অনুগ্রহ করে ইউজার আইডি লিখুন (বাতিল করতে /cancel)।", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_remove_admin_uid); return
    rid = int(txt)
    if remove_admin_db(rid):
        raw_send(m.chat.id, f"{PEM['ok']} <code>{rid}</code>-এর অ্যাডমিন পদ সরানো হয়েছে।", reply_keyboard=get_admin_panel_kb())
    else:
        raw_send(m.chat.id, f"{PEM['warn']} অ্যাডমিন পদ সরানো যায়নি।", reply_keyboard=get_admin_panel_kb())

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

def send_force_join_prompt(chat_id, uid):
    channels = get_force_channels()
    if not channels:
        return False

    kb = []
    for _, title, link in channels:
        kb.append([rbtn(f"{PEM['join']} চ্যানেলে জয়েন করুন", "5352597830089347330", "primary")])
    kb.append([rbtn(f"{PEM['check']} জয়েন করেছি", "6111726981760423576", "success")])

    text = (
        f"{PEM['warn']} <b>বট ব্যবহার করতে হলে অবশ্যই আমাদের চ্যানেলে জয়েন থাকতে হবে</b>\n\n"
        f"{PEM['pin']} অনুগ্রহ করে চ্যানেলে জয়েন করে <b>{PEM['check']} জয়েন করেছি</b> বাটনে চাপ দিন।"
    )
    for _, title, link in channels:
        text += f"\n{PEM['join']} <b>{title}</b>: {link}"

    raw_send(chat_id, text, reply_keyboard=kb)
    return True

def process_add_channel(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    if m.text and m.text.lower() == '/cancel':
        raw_send(m.chat.id, f"{PEM['no']} বাতিল করা হয়েছে।", reply_keyboard=get_main_kb(uid)); return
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
        raw_send(m.chat.id, f"{PEM['no']} Channel/group যোগ করা যায়নি।\n<code>{str(e)[:500]}</code>", reply_keyboard=get_admin_panel_kb())

def host_request_text(status, aid, ap):
    username = ap.get("username")
    uname = f"@{username}" if username else "নেই"
    created = datetime.fromtimestamp(ap.get("timestamp", time.time())).strftime("%Y-%m-%d %H:%M:%S")
    filename = ap.get("file_name", "অজানা")
    user_id = ap.get("user_id", "নেই")
    if status == "pending":
        heading = f"{PEM['rocket']} নতুন বট হোস্টিং রিকোয়েস্ট"
        status_line = f"অবস্থা: পেন্ডিং {PEM['wait']}"
    elif status == "approved":
        heading = f"{PEM['ok']} নতুন বট সফলভাবে হোস্ট করা হয়েছে {PEM['check']}"
        status_line = f"অবস্থা: সফল {PEM['check']}"
    else:
        heading = f"{PEM['no']} নতুন বট রিকোয়েস্ট বাতিল করা হয়েছে {PEM['no']}"
        status_line = f"অবস্থা: বাতিল {PEM['no']}"
    return (
        f"{heading}\n\n"
        f"{PEM['file']} ফাইলের তথ্য\n\n"
        f"নাম: {filename}\n"
        f"অর্ডার ID: {aid}\n"
        f"সময়: {created}\n\n"
        f"{PEM['user']} ক্লায়েন্ট তথ্য\n\n"
        f"ইউজারনেম: {uname}\n"
        f"ID: {user_id}\n\n"
        f"{status_line}"
    )

def publish_pending_host_request(aid, ap):
    markup = types.InlineKeyboardMarkup()
    markup.row(
        types.InlineKeyboardButton(f"{PEM['check']} APPROVE", callback_data=f"hostapprove:{aid}"),
        types.InlineKeyboardButton(f"{PEM['no']} CANCEL", callback_data=f"hostcancel:{aid}")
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
        f"{PEM['bell']} <b>নতুন ফাইল আপলোড — ৩-ধাপ স্ক্যান পাস ও অ্যাপ্রুভাল প্রয়োজন</b>\n\n"
        f"{PEM['user']} নাম: <b>{fname}</b>\n"
        f"{PEM['user']} ইউজারনেম: @{uname or 'নেই'}\n"
        f"{PEM['user']} ইউজার ID: <code>{uid}</code>\n\n"
        f"{PEM['file']} ফাইল: <code>{fn}</code>\n"
        f"{PEM['gear']} ধরন: <b>{ft.upper()}</b>"
        + (f"\n{PEM['file']} (ZIP আর্কাইভ)" if is_zip else "") +
        f"\n\n{PEM['pin']} অ্যাপ্রুভাল ID: <code>{aid}</code>\n\n"
        f"{PEM['wait']} চালু করতে Approve করুন, অথবা মুছে ফেলতে Reject করুন।\n\n"
        f"{PEM['join']} <code>approve {aid}</code> অথবা <code>reject {aid}</code>"
    )
    for admin in set([int(ADMIN_ID)] + list(admin_ids)):
        try:
            raw_send(admin, txt)
            if file_path and os.path.exists(file_path):
                with open(file_path, 'rb') as f:
                    bot.send_document(admin, f, caption=f"{PEM['file']} কোড ফাইল — অ্যাপ্রুভাল ID: {aid}")
        except Exception as e:
            logger.error(f"notify admin {admin}: {e}")

def notify_user_approved(uid, fn, ft):
    try:
        txt = (f"{PEM['ok']} <b>ফাইল অ্যাপ্রুভ ও চালু হয়েছে</b>\n\n"
               f"{PEM['file']} ফাইল: <code>{fn}</code>\n"
               f"{PEM['gear']} ধরন: {ft.upper()}\n\n"
               f"{PEM['rocket']} আপনার ফাইল এখন চলছে।")
        raw_send(uid, txt, reply_keyboard=get_main_kb(uid))
    except Exception as e: logger.error(f"notify_user_approved: {e}")

def notify_user_rejected(uid, fn, reason=""):
    try:
        txt = (f"{PEM['no']} <b>ফাইল রিজেক্ট করা হয়েছে</b>\n\n"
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
            bot.reply_to(message, f"{PEM['no']} কোনো .py বা .js ফাইল পাওয়া যায়নি।", parse_mode='HTML'); return

        threats, scan_report = run_three_stage_security_scan(os.path.join(tdir, main_s), ft=ft, extra_dir=tdir)
        if threats and uid not in admin_ids:
            auto_reject_malicious_upload(uid, message.from_user.username, message.from_user.first_name,
                                         main_s, ft, os.path.join(tdir, main_s), threats, message, scan_report=scan_report)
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
        txt = (f"{PEM['ok']} <b>৩-ধাপ সিকিউরিটি স্ক্যান পাস ও ফাইল গ্রহণ সম্পন্ন</b>\n\n"
               f"{PEM['wait']} <b>অ্যাডমিন অ্যাপ্রুভাল</b>-এর অপেক্ষায় আছে।\n"
               f"{PEM['pin']} অ্যাপ্রুভাল ID: <code>{aid}</code>")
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
        threats, scan_report = run_three_stage_security_scan(path, ft="js")
        if threats and uid not in admin_ids:
            auto_reject_malicious_upload(uid, message.from_user.username, message.from_user.first_name,
                                         fn, 'js', path, threats, message, scan_report=scan_report)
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
        txt = (f"{PEM['ok']} <b>৩-ধাপ সিকিউরিটি স্ক্যান পাস ও JS ফাইল গ্রহণ করা হয়েছে</b>\n\n"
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
        threats, scan_report = run_three_stage_security_scan(path, ft="py")
        if threats and uid not in admin_ids:
            auto_reject_malicious_upload(uid, message.from_user.username, message.from_user.first_name,
                                         fn, 'py', path, threats, message, scan_report=scan_report)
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
        txt = (f"{PEM['ok']} <b>৩-ধাপ সিকিউরিটি স্ক্যান পাস ও Python ফাইল গ্রহণ করা হয়েছে</b>\n\n"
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
        raw_send(chat_id, f"{PEM['ban']} <b>আপনি এই বট ব্যবহারে ব্যানকৃত</b>\nকারণ: {rsn}")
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
                f"{PEM['ok']} নতুন ইউজার\n{PEM['user']} {first_name}\n{PEM['pin']} @{username or 'নেই'}\n{PEM['key']} <code>{user_id}</code>",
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
    txt = (f"{PEM['hi']} <b>স্বাগতম, {first_name}</b>\n\n"
           f"{PEM['user']} ID: <code>{user_id}</code>\n"
           f"{PEM['pin']} ইউজারনেম: @{username or 'সেট করা নেই'}\n"
           f"{PEM['crown']} স্ট্যাটাস: {st}{exp_info}\n"
           f"{PEM['money']} পয়েন্ট: <code>{user_points.get(user_id, 0)}</code> | রেফার: <code>{referral_counts.get(user_id, 0)}</code>\n"
           f"{PEM['file']} ফাইল: {curr} / {lim_str}\n\n"
           f"{PEM['gear']} Python (`.py`) বা JS (`.js`) স্ক্রিপ্ট হোস্ট ও রান করুন।\n"
           f"{PEM['warn']} সব ফাইল ৩-ধাপে অটো-স্ক্যান হয় এবং চালানোর আগে <b>অ্যাডমিন অ্যাপ্রুভাল</b> লাগে।")
    raw_send(chat_id, txt, reply_keyboard=get_main_kb(user_id))

# --- Commands ---
@bot.message_handler(commands=['start', 'help'])
def cmd_start(m):
    parts = (m.text or "").split(maxsplit=1)
    payload = parts[1].strip() if len(parts) == 2 else None
    send_welcome(m.chat.id, m.from_user.id, m.from_user.first_name, m.from_user.username, start_payload=payload)

@bot.message_handler(commands=['admin'])
def cmd_admin(m):
    if m.from_user.id in admin_ids:
        raw_send(m.chat.id, f"{PEM['admin']} <b>অ্যাডমিন কন্ট্রোল প্যানেল</b>\n{PEM['pin']} যে অপশন সেট বা দেখতে চান তার বাটনে চাপ দিন।",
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
                    f"{PEM['ok']} <b>অ্যাপ্রুভ ও চালু করা হয়েছে</b>\n\n"
                    f"{PEM['user']} ইউজার: <code>{file_uid}</code>\n"
                    f"{PEM['file']} ফাইল: <code>{fn}</code>",
                    parse_mode='HTML')
            return True
        except Exception as e:
            logger.error(f"approve err: {e}", exc_info=True)
            if reply_message:
                bot.reply_to(reply_message, f"{PEM['no']} এরর: {e}", parse_mode='HTML')
            return False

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
            f"{PEM['no']} <b>বাতিল ও মুছে ফেলা হয়েছে</b>\n\n"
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
        bot.reply_to(m, f"{PEM['warn']} ব্যবহার: <code>approve ID</code> অথবা <code>reject ID</code>", parse_mode='HTML')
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
        bot.answer_callback_query(call.id, "রিকোয়েস্ট আপডেট হয়েছে।" if ok else "রিকোয়েস্ট পাওয়া যায়নি বা ইতিমধ্যে প্রসেস হয়েছে।")
    except Exception:
        pass

# --- Button Text Handler ---
@bot.message_handler(func=lambda m: m.text in [
    "⏍ My Account", "⎒ Refar And Earn",
    "⎘ Upload File", "⎅ Check Files",
    "⎅ Buy Premium plan", "⛃ Redden Code",
    "⍞ Bot Speed", "⎔ Bot Status",
    "⍚ Official Channel", "⏧Support Care",
    "♛ Admin Panel",
    "⍟ Set Refer Bonus", "⍟ Set Redeem Min",
    "⍟ Set Plan Price", "⛃ Create Redeem Code",
    "⌘ View Prices & Ref", "⊕ Add Sub",
    "⊖ Remove Sub", "⊕ Give Points",
    "⏍ Premium List", "⊘ Ban User",
    "✓ Unban User", "⎙ All Hosted Files",
    "⊖ Delete User File", "⌬ User Info",
    "⌁ Send DM", "⎔ Statistics",
    "◈ Broadcast", "⚿ Lock Bot",
    "▸ Running All Code", "⏳ Pending Queue",
    "⊕ Add Admin", "⊖ Remove Admin",
    "⊕ ADD CHANNEL", "⊖ REMOVE CHANNEL",
    f"{PEM['check']} জয়েন করেছি", "🔙 Back"
])
def handle_btn(m):
    global bot_locked
    t = m.text; uid = m.from_user.id

    if is_user_banned(uid):
        rsn = banned_users.get(uid, {}).get('reason', 'অ্যাডমিন কর্তৃক ব্যানকৃত')
        raw_send(m.chat.id, f"{PEM['ban']} <b>আপনি এই বট ব্যবহারে ব্যানকৃত</b>\nকারণ: {rsn}")
        return

    if t == f"{PEM['check']} জয়েন করেছি":
        if user_joined_required_channels(uid):
            send_welcome(m.chat.id, uid, m.from_user.first_name, m.from_user.username)
        else:
            send_force_join_prompt(m.chat.id, uid)
        return
    if uid not in admin_ids and not user_joined_required_channels(uid):
        send_force_join_prompt(m.chat.id, uid)
        return

    if t == "⏍ My Account":
        raw_send(m.chat.id, build_account_text(uid, m.from_user.first_name, m.from_user.username),
                 reply_keyboard=get_main_kb(uid))
    elif t == "⎒ Refar And Earn":
        raw_send(m.chat.id, build_refer_and_earn_text(uid),
                 reply_keyboard=get_main_kb(uid))
    elif t == "⍞ Bot Speed":
        raw_send(m.chat.id, build_bot_speed_text(), reply_keyboard=get_main_kb(uid))
    elif t == "⎔ Bot Status":
        raw_send(m.chat.id, build_bot_status_text(uid), reply_keyboard=get_main_kb(uid))
    elif t == "⎅ Buy Premium plan":
        pts = user_points.get(uid, 0)
        plan_lines = "\n".join(f"{PEM['run']} <b>{d} দিন</b> প্রিমিয়াম = <code>{p}</code> পয়েন্ট" for d, p in sorted(subscription_plans.items()))
        raw_send(
            m.chat.id,
            f"{PEM['money']} <b>প্রিমিয়াম প্ল্যানসমূহ</b>\n\n"
            f"{PEM['pin']} আপনার পয়েন্ট: <b>{pts}</b> (সর্বনিম্ন রিডিম: <b>{redeem_min_points}</b>)\n\n"
            f"{plan_lines}\n\n"
            f"{PEM['msg']} প্রিমিয়াম নিতে ওনার/সাপোর্টে যোগাযোগ করুন: {YOUR_USERNAME}\n"
            f"{PEM['pin']} অথবা পয়েন্ট দিয়ে নিতে লিখুন: <code>redeem DAYS</code> (যেমন: <code>redeem 7</code>)",
            reply_keyboard=get_main_kb(uid)
        )
    elif t == "⛃ Redden Code":
        msg = bot.reply_to(m, f"{PEM['key']} অনুগ্রহ করে আপনার রিডিম কোড লিখুন (বাতিল করতে /cancel):", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_user_redeem_code_input)
    elif t == "⍚ Official Channel":
        raw_send(m.chat.id, f"{PEM['msg']} <b>অফিসিয়াল চ্যানেল:</b>\n{UPDATE_CHANNEL}",
                 reply_keyboard=get_main_kb(uid))
    elif t == "⏧Support Care":
        raw_send(m.chat.id, f"{PEM['msg']} <b>সাপোর্ট কেয়ার:</b>\nhttps://t.me/{YOUR_USERNAME.replace('@', '')}",
                 reply_keyboard=get_main_kb(uid))
    elif t == "⍟ Set Refer Bonus":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['money']} কত পয়েন্ট রেফার বোনাস সেট করতে চান অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_set_refer_bonus)
    elif t == "⍟ Set Redeem Min":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['money']} সর্বনিম্ন কত পয়েন্টে রিডিম চালু করতে চান অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_set_redeem_min)
    elif t == "⍟ Set Plan Price":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['pin']} কত দিনের সাবস্ক্রিপশন প্ল্যানের প্রাইজ সেট করতে চান (দিন সংখ্যা) অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_set_plan_days)
    elif t == "⛃ Create Redeem Code":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['key']} কোডের ধরন লিখুন: <code>points</code> অথবা <code>days</code>", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_create_redeem_code_type)
    elif t == "⌘ View Prices & Ref":
        if uid not in admin_ids: return
        send_long_text(m.chat.id, build_plans_and_referral_text(), reply_keyboard=get_admin_panel_kb())
    elif t == "⊕ Add Sub":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['user']} যাকে সাবস্ক্রিপশন দেবেন তার ইউজার আইডি অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_add_sub_uid)
    elif t == "⊖ Remove Sub":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['user']} যার সাবস্ক্রিপশন সরাতে চান তার ইউজার আইডি অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_remove_sub_uid)
    elif t == "⊕ Give Points":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['user']} যাকে পয়েন্ট দেবেন তার ইউজার আইডি অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_give_pts_uid)
    elif t == "⊘ Ban User":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['ban']} যাকে ব্যান করবেন তার ইউজার আইডি অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_ban_uid)
    elif t == "✓ Unban User":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['ok']} যাকে আনব্যান করবেন তার ইউজার আইডি অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_unban_uid)
    elif t == "⊖ Delete User File":
        if uid not in admin_ids: return
        open_admin_delete_file_picker(m.chat.id, uid)
    elif t == "⌬ User Info":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['user']} যার বিস্তারিত তথ্য দেখতে চান তার ইউজার আইডি অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_user_info_uid)
    elif t == "⌁ Send DM":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['msg']} যাকে মেসেজ পাঠাবেন তার ইউজার আইডি অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_dm_uid)
    elif t == "⊕ Add Admin":
        if uid != OWNER_ID:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র ওনারের জন্য।", reply_keyboard=get_admin_panel_kb()); return
        msg = bot.reply_to(m, f"{PEM['crown']} যাকে অ্যাডমিন করবেন তার ইউজার আইডি অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_add_admin_uid)
    elif t == "⊖ Remove Admin":
        if uid != OWNER_ID:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র ওনারের জন্য।", reply_keyboard=get_admin_panel_kb()); return
        msg = bot.reply_to(m, f"{PEM['crown']} যার অ্যাডমিন পদ সরাবেন তার ইউজার আইডি অনুগ্রহ করে লিখুন:", parse_mode='HTML')
        bot.register_next_step_handler(msg, step_remove_admin_uid)
    elif t == "⎘ Upload File":
        limit = get_user_file_limit(uid); curr = get_user_file_count(uid)
        if curr >= limit:
            lim_str = str(limit) if limit != float('inf') else "আনলিমিটেড"
            raw_send(m.chat.id, f"{PEM['warn']} আপনার ফাইল লিমিট পূর্ণ ({curr}/{lim_str})।", reply_keyboard=get_main_kb(uid)); return
        raw_send(m.chat.id,
                 f"{PEM['file']} .py, .js অথবা .zip ফাইল পাঠান।\n{PEM['warn']} ৩-ধাপে অটো-স্ক্যান ও অ্যাডমিন অ্যাপ্রুভাল প্রয়োজন।",
                 reply_keyboard=get_main_kb(uid))
    elif t == "⎅ Check Files":
        files = user_files.get(uid, [])
        if not files:
            raw_send(m.chat.id, f"{PEM['file']} আপনার কোনো ফাইল নেই।", reply_keyboard=get_main_kb(uid)); return
        msg = f"{PEM['file']} <b>আপনার ফাইলসমূহ:</b>\n\n"
        kb = []
        for fn, ft in sorted(files):
            r = is_bot_running(uid, fn)
            icon = PEM['run'] if r else PEM['stop']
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
    elif t == "⊘ Banned Users":
        if uid not in admin_ids:
            raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        send_long_text(m.chat.id, build_banned_users_report(), reply_keyboard=get_admin_panel_kb())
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
               f"{PEM['run']} চালু আছে: {running}\n"
               f"{PEM['wait']} পেন্ডিং: {len(pending_approvals)}\n"
               f"{PEM['ban']} ব্যানকৃত: {len(banned_users)}\n"
               f"{PEM['lock']} বট অবস্থা: {'লকড' if bot_locked else 'আনলকড'}\n"
               f"{PEM['pin']} Firebase: {'Active' if firebase_enabled else 'Local'}\n"
               f"{PEM['gear']} আপনার বট: {mine}")
        raw_send(m.chat.id, msg, reply_keyboard=get_admin_panel_kb() if uid in admin_ids else get_main_kb(uid))
    elif t == "◈ Broadcast":
        if uid not in admin_ids: raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        msg = bot.reply_to(m, f"{PEM['msg']} ব্রডকাস্ট মেসেজ পাঠান।\nবাতিল করতে /cancel লিখুন।", parse_mode='HTML')
        bot.register_next_step_handler(msg, process_broadcast)
    elif t == "⚿ Lock Bot":
        if uid not in admin_ids: raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        bot_locked = not bot_locked
        save_setting_db("bot_locked", "1" if bot_locked else "0")
        raw_send(m.chat.id, f"{PEM['ok']} {'বট লক করা হয়েছে।' if bot_locked else 'বট আনলক করা হয়েছে।'}", reply_keyboard=get_admin_panel_kb())
    elif t == "▸ Running All Code":
        if uid not in admin_ids: raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        run_all_scripts(m)
    elif t == "♛ Admin Panel":
        if uid not in admin_ids: raw_send(m.chat.id, f"{PEM['no']} শুধুমাত্র অ্যাডমিনদের জন্য।", reply_keyboard=get_main_kb(uid)); return
        raw_send(m.chat.id,
                 f"{PEM['crown']} <b>অ্যাডমিন কন্ট্রোল প্যানেল</b>\n{PEM['pin']} যেকোনো বাটনে চাপ দিলে বট আপনার কাছে প্রয়োজনীয় তথ্য চাইবে।",
                 reply_keyboard=get_admin_panel_kb())
    elif t == "⊕ ADD CHANNEL":
        if uid not in admin_ids: return
        msg = bot.reply_to(m, f"{PEM['pin']} Channel/group @username বা public t.me link পাঠান।\nবাতিল করতে /cancel লিখুন।", parse_mode='HTML')
        bot.register_next_step_handler(msg, process_add_channel)
    elif t == "⊖ REMOVE CHANNEL":
        if uid not in admin_ids: return
        channels = get_force_channels()
        if not channels:
            raw_send(m.chat.id, f"{PEM['warn']} কোনো চ্যানেল যোগ করা নেই।", reply_keyboard=get_admin_panel_kb()); return
        kb = [[rbtn(f"{PEM['no']} Remove {title}", "6188343249791358585", "danger")] for _, title, _ in channels]
        kb.append([rbtn("🔙 Back", "6109360506319935223", "primary")])
        raw_send(m.chat.id, f"{PEM['rem']} <b>রিমুভ করার জন্য চ্যানেল নির্বাচন করুন:</b>", reply_keyboard=kb)
    elif t == "🔙 Back":
        admin_delete_picker_map.pop(uid, None)
        raw_send(m.chat.id, f"{PEM['pin']} মূল মেনু।", reply_keyboard=get_main_kb(uid))

# --- Admin Delete File Picker Selection ---
@bot.message_handler(func=lambda m: m.from_user and m.from_user.id in admin_delete_picker_map and m.text in admin_delete_picker_map.get(m.from_user.id, {}))
def handle_admin_picked_file_delete(m):
    uid = m.from_user.id
    if uid not in admin_ids:
        return
    picker = admin_delete_picker_map.get(uid, {})
    target = picker.get(m.text)
    if not target:
        raw_send(m.chat.id, f"{PEM['no']} ফাইলটি পাওয়া যায়নি।", reply_keyboard=get_admin_panel_kb())
        return
    owner_id, fn = target
    delete_hosted_file_completely(owner_id, fn)
    raw_send(
        m.chat.id,
        f"{PEM['ok']} <b>ফাইল বন্ধ ও ডিলিট করা হয়েছে</b>\n\n"
        f"{PEM['user']} ইউজার ID: <code>{owner_id}</code>\n"
        f"{PEM['file']} ফাইল: <code>{fn}</code>",
        reply_keyboard=get_admin_panel_kb()
    )
    open_admin_delete_file_picker(m.chat.id, uid)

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
            f"{PEM['no']} পর্যাপ্ত পয়েন্ট নেই\n"
            f"{PEM['run']} প্রয়োজনীয় পয়েন্ট: <b>{cost}</b> (সর্বনিম্ন রিডিম: <b>{redeem_min_points}</b>)\n"
            f"{PEM['run']} আপনার বর্তমান পয়েন্ট: <b>{curr_pts}</b>",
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
        f"{PEM['ok']} <b>সাবস্ক্রিপশন রিডিম সফল</b>\n\n"
        f"{PEM['run']} যুক্ত হয়েছে: <b>{days} দিন</b> প্রিমিয়াম\n"
        f"{PEM['run']} খরচ হয়েছে: <code>{cost}</code> পয়েন্ট\n"
        f"{PEM['run']} অবশিষ্ট পয়েন্ট: <code>{user_points.get(uid, 0)}</code>\n"
        f"{PEM['run']} মেয়াদ শেষ: <b>{new_exp:%Y-%m-%d}</b>",
        reply_keyboard=get_main_kb(uid)
    )

# --- Remove Force Channel Buttons ---
@bot.message_handler(func=lambda m: m.text and m.text.startswith(f"{PEM['no']} Remove "))
def handle_remove_force_channel(m):
    uid = m.from_user.id
    if uid not in admin_ids: return
    title = m.text[len(f"{PEM['no']} Remove "):].strip()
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
    uid = m.from_user.id
    if is_user_banned(uid):
        rsn = banned_users.get(uid, {}).get('reason', 'অ্যাডমিন কর্তৃক ব্যানকৃত')
        raw_send(m.chat.id, f"{PEM['ban']} <b>আপনি এই বট ব্যবহারে ব্যানকৃত</b>\nকারণ: {rsn}")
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
        raw_send(m.chat.id, f"{PEM['ok']} {fn} মুছে ফেলা হয়েছে।", reply_keyboard=get_main_kb(uid))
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

# --- Document Handler ---
@bot.message_handler(content_types=['document'])
def handle_doc(m):
    uid = m.from_user.id
    doc = m.document
    if is_user_banned(uid):
        rsn = banned_users.get(uid, {}).get('reason', 'অ্যাডমিন কর্তৃক ব্যানকৃত')
        raw_send(m.chat.id, f"{PEM['ban']} <b>আপনি এই বট ব্যবহারে ব্যানকৃত</b>\nকারণ: {rsn}")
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
        bot.edit_message_text(f"{PEM['ok']} ডাউনলোড সম্পন্ন। ৩-ধাপে সিকিউরিটি স্ক্যান হচ্ছে...", m.chat.id, wm.message_id, parse_mode='HTML')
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
    raw_send(chat_id, f"{PEM['ok']} <b>ব্রডকাস্ট সম্পন্ন হয়েছে</b>\n\n{PEM['check']} পাঠানো হয়েছে: {sent}\n{PEM['no']} ব্যর্থ: {failed}\n{PEM['ban']} ব্লকড/নিষ্ক্রিয়: {blocked}\n{PEM['user']} মোট: {total}")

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
    msg = f"{PEM['ok']} চালু হয়েছে: {started}টি\n{PEM['user']} ইউজার: {users_count}জন\n"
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
    logger.info("=" * 40 + f"\nবট চালু হচ্ছে...\nওনার: {OWNER_ID}\nঅ্যাডমিন: {admin_ids}\nFirebase: {firebase_enabled}\n" + "=" * 40)
    keep_alive()
    logger.info("পোলিং শুরু হয়েছে...")
    while True:
        try:
            bot.infinity_polling(logger_level=logging.INFO, timeout=60, long_polling_timeout=30)
        except requests.exceptions.ReadTimeout:
            logger.warning("ReadTimeout হয়েছে। ৫ সেকেন্ড অপেক্ষা..."); time.sleep(5)
        except requests.exceptions.ConnectionError as ce:
            logger.error(f"ConnError: {ce}। ১৫ সেকেন্ড অপেক্ষা..."); time.sleep(15)
        except Exception as e:
            logger.critical(f"পোলিং এরর: {e}", exc_info=True); time.sleep(30)
        finally:
            time.sleep(1)
