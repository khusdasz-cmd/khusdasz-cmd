"""Simulate a lost publication receipt. No network or account access."""
import sqlite3


def reserve(db, event, column, approved):
    if not approved:
        return False
    with db:
        result = db.execute(
            "INSERT INTO jobs VALUES (?, ?, 'pending') ON CONFLICT(event) DO NOTHING",
            (event, column),
        )
    return result.rowcount == 1


def reconcile(db, event, confirmed):
    # A missing receipt is ambiguous. Never turn it into a new submission.
    if confirmed:
        with db:
            db.execute("UPDATE jobs SET state='published' WHERE event=? AND state='pending'",
                       (event,))
    return db.execute("SELECT state FROM jobs WHERE event=?", (event,)).fetchone()[0]


def create_db():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE jobs(event TEXT PRIMARY KEY, col TEXT, state TEXT)")
    return db


if __name__ == "__main__":
    db = create_db()
    event = "fictional-release-01"
    print("未审核可提交", reserve(db, event, "日报", False))
    print("审核后首次提交", reserve(db, event, "日报", True))
    print("回执超时", reconcile(db, event, False))
    print("另一栏目可重复提交", reserve(db, event, "深读", True))
    print("平台确认后", reconcile(db, event, True))
    db.close()
