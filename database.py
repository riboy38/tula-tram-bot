import sqlite3
import time
from typing import List

DB_NAME = "bot.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS subscribers (
        user_id INTEGER PRIMARY KEY
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS processed_messages (
        channel TEXT,
        message_id INTEGER,
        PRIMARY KEY(channel, message_id)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS route_notifications (
        route TEXT,
        timestamp INTEGER
    )
    """)

    conn.commit()
    conn.close()


# === Subscribers ===

def add_subscriber(user_id: int):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("INSERT OR IGNORE INTO subscribers (user_id) VALUES (?)", (user_id,))
    conn.commit()
    conn.close()


def remove_subscriber(user_id: int):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("DELETE FROM subscribers WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()


def get_subscribers() -> List[int]:
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT user_id FROM subscribers")
    users = [row[0] for row in cur.fetchall()]
    conn.close()
    return users


def is_subscribed(user_id: int) -> bool:
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM subscribers WHERE user_id = ?", (user_id,))
    result = cur.fetchone()
    conn.close()
    return result is not None


# === Message Deduplication ===

def is_processed(channel: str, message_id: int) -> bool:
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "SELECT 1 FROM processed_messages WHERE channel = ? AND message_id = ?",
        (channel, message_id),
    )
    result = cur.fetchone()
    conn.close()
    return result is not None


def mark_processed(channel: str, message_id: int):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "INSERT OR IGNORE INTO processed_messages (channel, message_id) VALUES (?, ?)",
        (channel, message_id),
    )
    conn.commit()
    conn.close()


# === Route Spam Protection ===

def can_notify_route(route: str, cooldown_minutes: int) -> bool:
    now = int(time.time())
    threshold = now - cooldown_minutes * 60

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM route_notifications WHERE timestamp < ?",
        (threshold,),
    )

    cur.execute(
        "SELECT 1 FROM route_notifications WHERE route = ? AND timestamp >= ?",
        (route, threshold),
    )

    result = cur.fetchone()
    conn.commit()
    conn.close()

    return result is None


def mark_route_notified(route: str):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO route_notifications (route, timestamp) VALUES (?, ?)",
        (route, int(time.time())),
    )
    conn.commit()
    conn.close()
