"""
SQLite Persistence, Anti-Abuse Rate Limiter, Entitlements (3-Pack / Weekly Pass),
Redeem Codes, and Conversion Funnel Analytics for Glyph Oracle (一字触机).
Zero external dependencies (Python 3 stdlib sqlite3 + threading lock).
"""

import hashlib
import json
import os
import secrets
import sqlite3
import string
import threading
import time
from pathlib import Path

_DB_LOCK = threading.RLock()
_ALPHABET = "23456789abcdefghjkmnpqrstuvwxyz"
_CODE_ALPHABET = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ"


def _gen_id(length: int = 10) -> str:
    return "".join(secrets.choice(_ALPHABET) for _ in range(length))


def _gen_redeem_code() -> str:
    raw = "".join(secrets.choice(_CODE_ALPHABET) for _ in range(8))
    return f"{raw[:4]}-{raw[4:]}"


class OracleStore:
    def __init__(self, db_path: Path, salt: str = "glyph-oracle-v3"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.salt = salt
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), timeout=15.0, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        return conn

    def _init_db(self):
        with _DB_LOCK:
            conn = self._connect()
            try:
                conn.executescript(
                    """
                    CREATE TABLE IF NOT EXISTS readings (
                        id TEXT PRIMARY KEY,
                        client_id TEXT NOT NULL,
                        ip_hash TEXT NOT NULL,
                        market TEXT NOT NULL,
                        lang TEXT NOT NULL,
                        category TEXT,
                        question TEXT,
                        options_note TEXT,
                        hint_char TEXT,
                        pure_art_png TEXT,
                        telemetry_json TEXT,
                        free_reading_json TEXT,
                        deep_guidance_json TEXT,
                        is_unlocked INTEGER NOT NULL DEFAULT 0,
                        unlock_plan TEXT,
                        order_id TEXT,
                        followup_remaining INTEGER NOT NULL DEFAULT 2,
                        followups_json TEXT NOT NULL DEFAULT '[]',
                        ref_id TEXT,
                        created_at REAL NOT NULL
                    );
                    CREATE INDEX IF NOT EXISTS idx_readings_client_ts ON readings(client_id, created_at);
                    CREATE INDEX IF NOT EXISTS idx_readings_ip_ts ON readings(ip_hash, created_at);

                    CREATE TABLE IF NOT EXISTS orders (
                        order_id TEXT PRIMARY KEY,
                        reading_id TEXT NOT NULL,
                        client_id TEXT NOT NULL,
                        market TEXT NOT NULL,
                        plan TEXT NOT NULL,
                        provider TEXT NOT NULL,
                        amount_display TEXT NOT NULL,
                        amount_cents INTEGER NOT NULL,
                        currency TEXT NOT NULL,
                        status TEXT NOT NULL DEFAULT 'pending',
                        external_id TEXT,
                        pass_token TEXT,
                        created_at REAL NOT NULL,
                        paid_at REAL
                    );
                    CREATE INDEX IF NOT EXISTS idx_orders_reading ON orders(reading_id);

                    CREATE TABLE IF NOT EXISTS passes (
                        pass_token TEXT PRIMARY KEY,
                        client_id TEXT NOT NULL,
                        market TEXT NOT NULL,
                        plan_type TEXT NOT NULL,
                        uses_remaining INTEGER NOT NULL DEFAULT 0,
                        expires_at REAL NOT NULL DEFAULT 0,
                        created_at REAL NOT NULL
                    );
                    CREATE INDEX IF NOT EXISTS idx_passes_client ON passes(client_id);

                    CREATE TABLE IF NOT EXISTS redeem_codes (
                        code TEXT PRIMARY KEY,
                        plan TEXT NOT NULL,
                        market TEXT NOT NULL DEFAULT 'any',
                        max_uses INTEGER NOT NULL DEFAULT 1,
                        used_count INTEGER NOT NULL DEFAULT 0,
                        note TEXT,
                        created_at REAL NOT NULL
                    );

                    CREATE TABLE IF NOT EXISTS events (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        ts REAL NOT NULL,
                        event_name TEXT NOT NULL,
                        market TEXT,
                        client_id TEXT,
                        reading_id TEXT,
                        ref_id TEXT,
                        meta_json TEXT
                    );
                    CREATE INDEX IF NOT EXISTS idx_events_name_ts ON events(event_name, ts);
                    """
                )
                # Ensure a permanent founder test redeem code exists
                now = time.time()
                conn.execute(
                    """
                    INSERT OR IGNORE INTO redeem_codes (code, plan, market, max_uses, used_count, note, created_at)
                    VALUES ('VIP8-8888', 'pass', 'any', 999, 0, 'Founder test & VIP seed code', ?)
                    """,
                    (now,),
                )
                conn.commit()
            finally:
                conn.close()

    def hash_ip(self, ip: str) -> str:
        return hashlib.sha256(f"{self.salt}:{ip}".encode("utf-8")).hexdigest()[:24]

    # ------------------------------------------------------------------
    # Anti-Abuse Rate Limiter (Protects MiniMax API Wallet!)
    # ------------------------------------------------------------------
    def check_rate_limit(
        self,
        client_id: str,
        ip_hash: str,
        daily_user_limit: int = 8,
        global_hourly_cap: int = 180,
    ) -> tuple:
        """
        Returns (allowed: bool, reason_zh: str, reason_en: str).
        Active paid pass holders bypass per-user daily free limit!
        """
        now = time.time()
        day_ago = now - 86400
        hour_ago = now - 3600

        with _DB_LOCK:
            conn = self._connect()
            try:
                # 1. Global circuit breaker against bot DDoS
                total_hr = conn.execute(
                    "SELECT COUNT(*) AS c FROM readings WHERE created_at >= ?",
                    (hour_ago,),
                ).fetchone()["c"]
                if total_hr >= global_hourly_cap:
                    return (
                        False,
                        "当前问字人数爆满，星盘正蓄力中，请稍候几分钟再试。",
                        "Sanctuary is at peak capacity right now. Please try again in a few minutes.",
                    )

                # 2. Check if client holds an active paid pass
                active_pass = self._find_active_pass_conn(conn, client_id, now)
                if active_pass:
                    return (True, "", "")

                # 3. Per-device / IP 24h free quota
                user_cnt = conn.execute(
                    "SELECT COUNT(*) AS c FROM readings WHERE (client_id = ? OR ip_hash = ?) AND created_at >= ?",
                    (client_id, ip_hash, day_ago),
                ).fetchone()["c"]
                if user_cnt >= daily_user_limit:
                    return (
                        False,
                        f"今日免费测字次数（{daily_user_limit}次）已满。开通「三次随心卡」或明日再来启封新机。",
                        f"You have used all {daily_user_limit} free readings today. Unlock a Pass or return tomorrow.",
                    )
                return (True, "", "")
            finally:
                conn.close()

    def _find_active_pass_conn(self, conn: sqlite3.Connection, client_id: str, now: float):
        if not client_id:
            return None
        rows = conn.execute(
            "SELECT * FROM passes WHERE client_id = ? ORDER BY created_at DESC",
            (client_id,),
        ).fetchall()
        for r in rows:
            if r["plan_type"] == "cn_3pack" and r["uses_remaining"] > 0:
                return dict(r)
            if r["plan_type"] == "global_weekly" and r["expires_at"] > now:
                return dict(r)
        return None

    def get_active_pass(self, client_id: str):
        with _DB_LOCK:
            conn = self._connect()
            try:
                return self._find_active_pass_conn(conn, client_id, time.time())
            finally:
                conn.close()

    # ------------------------------------------------------------------
    # Readings Lifecycle
    # ------------------------------------------------------------------
    def create_reading(
        self,
        client_id: str,
        ip_hash: str,
        market: str,
        lang: str,
        category: str,
        question: str,
        options_note: str,
        hint_char: str,
        pure_art_png: str,
        telemetry: dict,
        free_reading: dict,
        ref_id: str = "",
    ) -> dict:
        rid = _gen_id(10)
        now = time.time()
        with _DB_LOCK:
            conn = self._connect()
            try:
                # Auto-consume active pass if user owns one!
                is_unlocked = 0
                unlock_plan = None
                active_pass = self._find_active_pass_conn(conn, client_id, now)
                if active_pass:
                    is_unlocked = 1
                    unlock_plan = active_pass["plan_type"]
                    if active_pass["plan_type"] == "cn_3pack":
                        conn.execute(
                            "UPDATE passes SET uses_remaining = MAX(0, uses_remaining - 1) WHERE pass_token = ?",
                            (active_pass["pass_token"],),
                        )

                conn.execute(
                    """
                    INSERT INTO readings (
                        id, client_id, ip_hash, market, lang, category, question, options_note,
                        hint_char, pure_art_png, telemetry_json, free_reading_json,
                        deep_guidance_json, is_unlocked, unlock_plan, followup_remaining,
                        followups_json, ref_id, created_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, ?, ?, 2, '[]', ?, ?)
                    """,
                    (
                        rid,
                        client_id,
                        ip_hash,
                        market,
                        lang,
                        category,
                        question,
                        options_note,
                        hint_char,
                        pure_art_png,
                        json.dumps(telemetry, ensure_ascii=False),
                        json.dumps(free_reading, ensure_ascii=False),
                        is_unlocked,
                        unlock_plan,
                        ref_id or "",
                        now,
                    ),
                )
                conn.commit()
                return {
                    "reading_id": rid,
                    "is_unlocked": bool(is_unlocked),
                    "unlock_plan": unlock_plan,
                    "followup_remaining": 2,
                }
            finally:
                conn.close()

    def save_deep_guidance(self, reading_id: str, deep_guidance: dict):
        with _DB_LOCK:
            conn = self._connect()
            try:
                conn.execute(
                    "UPDATE readings SET deep_guidance_json = ? WHERE id = ?",
                    (json.dumps(deep_guidance, ensure_ascii=False), reading_id),
                )
                conn.commit()
            finally:
                conn.close()

    def get_reading(self, reading_id: str, include_locked_deep: bool = False):
        if not reading_id:
            return None
        with _DB_LOCK:
            conn = self._connect()
            try:
                row = conn.execute("SELECT * FROM readings WHERE id = ?", (reading_id,)).fetchone()
                if not row:
                    return None
                unlocked = bool(row["is_unlocked"])
                deep = json.loads(row["deep_guidance_json"]) if row["deep_guidance_json"] else None
                return {
                    "reading_id": row["id"],
                    "client_id": row["client_id"],
                    "market": row["market"],
                    "lang": row["lang"],
                    "category": row["category"],
                    "question": row["question"],
                    "options_note": row["options_note"],
                    "hint_char": row["hint_char"],
                    "pure_art_png": row["pure_art_png"],
                    "telemetry": json.loads(row["telemetry_json"] or "{}"),
                    "reading": json.loads(row["free_reading_json"] or "{}"),
                    "deep_ready": deep is not None,
                    "deep_guidance": deep if (unlocked or include_locked_deep) else None,
                    "is_unlocked": unlocked,
                    "unlock_plan": row["unlock_plan"],
                    "followup_remaining": row["followup_remaining"],
                    "followups": json.loads(row["followups_json"] or "[]"),
                    "created_at": row["created_at"],
                }
            finally:
                conn.close()

    def record_followup(self, reading_id: str, q: str, a: str) -> int:
        with _DB_LOCK:
            conn = self._connect()
            try:
                row = conn.execute(
                    "SELECT followup_remaining, followups_json FROM readings WHERE id = ?",
                    (reading_id,),
                ).fetchone()
                if not row:
                    return 0
                rem = max(0, int(row["followup_remaining"]) - 1)
                history = json.loads(row["followups_json"] or "[]")
                history.append({"q": q, "a": a, "ts": time.time()})
                conn.execute(
                    "UPDATE readings SET followup_remaining = ?, followups_json = ? WHERE id = ?",
                    (rem, json.dumps(history, ensure_ascii=False), reading_id),
                )
                conn.commit()
                return rem
            finally:
                conn.close()

    # ------------------------------------------------------------------
    # Orders, Unlocking & Redeem Codes
    # ------------------------------------------------------------------
    def create_order(
        self,
        reading_id: str,
        client_id: str,
        market: str,
        plan: str,
        provider: str,
        amount_display: str,
        amount_cents: int,
        currency: str,
        external_id: str = "",
    ) -> str:
        order_id = "ord_" + _gen_id(12)
        now = time.time()
        with _DB_LOCK:
            conn = self._connect()
            try:
                conn.execute(
                    """
                    INSERT INTO orders (
                        order_id, reading_id, client_id, market, plan, provider,
                        amount_display, amount_cents, currency, status, external_id, created_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending', ?, ?)
                    """,
                    (
                        order_id,
                        reading_id,
                        client_id,
                        market,
                        plan,
                        provider,
                        amount_display,
                        amount_cents,
                        currency,
                        external_id,
                        now,
                    ),
                )
                conn.commit()
                return order_id
            finally:
                conn.close()

    def get_order(self, order_id: str):
        with _DB_LOCK:
            conn = self._connect()
            try:
                row = conn.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,)).fetchone()
                return dict(row) if row else None
            finally:
                conn.close()

    def mark_order_paid(self, order_id: str, external_id: str = "") -> dict:
        now = time.time()
        with _DB_LOCK:
            conn = self._connect()
            try:
                ord_row = conn.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,)).fetchone()
                if not ord_row:
                    raise ValueError("Order not found")

                if ord_row["status"] == "paid":
                    return dict(ord_row)

                pass_token = None
                if ord_row["plan"] == "pass":
                    pass_token = "pass_" + _gen_id(10)
                    if ord_row["market"] == "cn":
                        # 3-pack: current reading counts as 1st use, 2 remaining for future readings
                        conn.execute(
                            """
                            INSERT INTO passes (pass_token, client_id, market, plan_type, uses_remaining, expires_at, created_at)
                            VALUES (?, ?, 'cn', 'cn_3pack', 2, 0, ?)
                            """,
                            (pass_token, ord_row["client_id"], now),
                        )
                    else:
                        # Global 7-day unlimited weekly pass
                        conn.execute(
                            """
                            INSERT INTO passes (pass_token, client_id, market, plan_type, uses_remaining, expires_at, created_at)
                            VALUES (?, ?, 'global', 'global_weekly', 999, ?, ?)
                            """,
                            (pass_token, ord_row["client_id"], now + 7 * 86400, now),
                        )

                conn.execute(
                    """
                    UPDATE orders
                    SET status = 'paid', external_id = COALESCE(NULLIF(?, ''), external_id),
                        pass_token = ?, paid_at = ?
                    WHERE order_id = ?
                    """,
                    (external_id, pass_token, now, order_id),
                )
                conn.execute(
                    """
                    UPDATE readings
                    SET is_unlocked = 1, unlock_plan = ?, order_id = ?
                    WHERE id = ?
                    """,
                    (ord_row["plan"], order_id, ord_row["reading_id"]),
                )
                conn.commit()
                updated = conn.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,)).fetchone()
                return dict(updated)
            finally:
                conn.close()

    def redeem_code_unlock(self, code: str, reading_id: str, client_id: str, market: str) -> tuple:
        """
        Redeem an activation code (for Xiaohongshu / WeChat / KOL / VIP users).
        Returns (ok: bool, message: str, plan: str).
        """
        norm = code.strip().upper()
        if len(norm) == 8 and "-" not in norm:
            norm = f"{norm[:4]}-{norm[4:]}"

        with _DB_LOCK:
            conn = self._connect()
            try:
                row = conn.execute("SELECT * FROM redeem_codes WHERE code = ?", (norm,)).fetchone()
                if not row:
                    return (False, "口令无效，请核对后重试 / Invalid activation code", "")
                if row["used_count"] >= row["max_uses"]:
                    return (False, "该口令已被使用完 / This code has already been redeemed", "")
                if row["market"] not in ("any", market):
                    return (False, "该口令不适用于当前版本 / Code market mismatch", "")

                conn.execute(
                    "UPDATE redeem_codes SET used_count = used_count + 1 WHERE code = ?",
                    (norm,),
                )
                conn.commit()
            finally:
                conn.close()

        plan = row["plan"]
        order_id = self.create_order(
            reading_id=reading_id,
            client_id=client_id,
            market=market,
            plan=plan,
            provider="redeem",
            amount_display="REDEEM",
            amount_cents=0,
            currency="CNY" if market == "cn" else "USD",
            external_id=norm,
        )
        self.mark_order_paid(order_id, external_id=norm)
        return (True, "OK", plan)

    def generate_redeem_codes(self, plan: str = "single", market: str = "cn", count: int = 20, note: str = "") -> list:
        count = max(1, min(200, int(count)))
        now = time.time()
        codes = []
        with _DB_LOCK:
            conn = self._connect()
            try:
                for _ in range(count):
                    c = _gen_redeem_code()
                    conn.execute(
                        """
                        INSERT INTO redeem_codes (code, plan, market, max_uses, used_count, note, created_at)
                        VALUES (?, ?, ?, 1, 0, ?, ?)
                        """,
                        (c, plan, market, note, now),
                    )
                    codes.append(c)
                conn.commit()
                return codes
            finally:
                conn.close()

    # ------------------------------------------------------------------
    # Funnel & Viral Attribution Analytics
    # ------------------------------------------------------------------
    def log_event(
        self,
        event_name: str,
        market: str = "",
        client_id: str = "",
        reading_id: str = "",
        ref_id: str = "",
        meta: dict = None,
    ):
        with _DB_LOCK:
            conn = self._connect()
            try:
                conn.execute(
                    """
                    INSERT INTO events (ts, event_name, market, client_id, reading_id, ref_id, meta_json)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        time.time(),
                        event_name,
                        market or "",
                        client_id or "",
                        reading_id or "",
                        ref_id or "",
                        json.dumps(meta or {}, ensure_ascii=False),
                    ),
                )
                conn.commit()
            finally:
                conn.close()

    def get_analytics_summary(self, days: int = 30) -> dict:
        since = time.time() - days * 86400
        with _DB_LOCK:
            conn = self._connect()
            try:
                ev_rows = conn.execute(
                    """
                    SELECT market, event_name, COUNT(*) AS total, COUNT(DISTINCT NULLIF(client_id, '')) AS uv
                    FROM events WHERE ts >= ?
                    GROUP BY market, event_name
                    """,
                    (since,),
                ).fetchall()

                by_market = {"cn": {}, "global": {}, "all": {}}
                for r in ev_rows:
                    m = r["market"] if r["market"] in ("cn", "global") else "cn"
                    en = r["event_name"]
                    by_market[m][en] = {"events": r["total"], "uv": r["uv"]}
                    prev = by_market["all"].get(en, {"events": 0, "uv": 0})
                    by_market["all"][en] = {
                        "events": prev["events"] + r["total"],
                        "uv": prev["uv"] + r["uv"],
                    }

                rev_rows = conn.execute(
                    """
                    SELECT currency, provider, COUNT(*) AS cnt, SUM(amount_cents) AS cents
                    FROM orders
                    WHERE status = 'paid' AND created_at >= ?
                    GROUP BY currency, provider
                    """,
                    (since,),
                ).fetchall()
                revenue = [dict(r) for r in rev_rows]

                recent_readings = [
                    dict(r)
                    for r in conn.execute(
                        """
                        SELECT id, market, category, question, hint_char, is_unlocked, unlock_plan, ref_id, created_at
                        FROM readings ORDER BY created_at DESC LIMIT 20
                        """
                    ).fetchall()
                ]

                unused_codes = [
                    dict(r)
                    for r in conn.execute(
                        """
                        SELECT code, plan, market, max_uses, used_count, note
                        FROM redeem_codes WHERE used_count < max_uses
                        ORDER BY created_at DESC LIMIT 50
                        """
                    ).fetchall()
                ]

                return {
                    "window_days": days,
                    "funnel": by_market,
                    "revenue": revenue,
                    "recent_readings": recent_readings,
                    "active_redeem_codes": unused_codes,
                }
            finally:
                conn.close()
