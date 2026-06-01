"""
Vercel Serverless Entry Point for Accounts.AI
----------------------------------------------
This file replaces `python app.py` for production deployment.
Vercel routes ALL requests here via vercel.json.

Key responsibilities:
  1. Copy the bundled read-only database.db → /tmp/database.db (writable)
  2. Disable Flask-SocketIO (not supported on serverless)
  3. Export the Flask WSGI `app` object for Vercel's Python runtime
"""

import os
import sys
import shutil

# ── 1. Ensure parent directory is importable ───────────────────────────────
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# ── 2. Mark that we're running on Vercel ──────────────────────────────────
os.environ.setdefault('VERCEL', '1')

# ── 3. Copy database to /tmp on cold start (Vercel fs is read-only) ───────
SEED_DB = os.path.join(ROOT_DIR, 'database.db')
TMP_DB  = '/tmp/database.db'

if not os.path.exists(TMP_DB):
    if os.path.exists(SEED_DB):
        shutil.copy2(SEED_DB, TMP_DB)
        print(f"[Vercel] Copied seed database → {TMP_DB}")
    else:
        # No seed DB — create a fresh one by running the schema + seed
        print("[Vercel] No seed database found. Initialising fresh database...")
        os.environ['DATABASE_PATH'] = TMP_DB
        try:
            from database.seed import seed_database
            seed_database()
            print("[Vercel] Fresh database seeded successfully.")
        except Exception as e:
            print(f"[Vercel] Warning: Could not seed database: {e}")

# ── 4. Import the Flask app (SocketIO is auto-disabled inside app.py) ─────
from app import app  # noqa: E402  — must come after env vars are set

# ── 5. Vercel calls this `app` object as the WSGI handler ─────────────────
# No if __name__ == '__main__' block needed — Vercel handles lifecycle.
