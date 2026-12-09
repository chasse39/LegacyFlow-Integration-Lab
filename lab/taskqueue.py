"""LegacyFlow lab: local SQLite task queue (temporary stand-in for Supabase+n8n).
Features: locking, execution timeouts, retry limits, duplicate prevention, resume."""
import sqlite3, time, json, os, hashlib, datetime as dt
DB = os.path.join(os.path.dirname(__file__), "..", "lab.db")
STATUSES = ["Pending","Assigned","In progress","Awaiting access","Awaiting approval",
 "Awaiting dependency","Testing","Passed","Failed","Completed","Verified"]
def now(): return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
def conn():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; return c
def init():
    c = conn()
    c.executescript("""
    CREATE TABLE IF NOT EXISTS tasks(
      task_id TEXT PRIMARY KEY, title TEXT, agent TEXT, description TEXT, priority INT DEFAULT 3,
      dependencies TEXT DEFAULT '[]', status TEXT DEFAULT 'Pending', created TEXT, updated TEXT,
      completed TEXT, output TEXT, test_outcome TEXT, error_code TEXT, retry_count INT DEFAULT 0,
      max_retries INT DEFAULT 2, auth_status TEXT DEFAULT 'none needed', usage_cost REAL DEFAULT 0,
      next_action TEXT, dedupe_key TEXT UNIQUE, lock_owner TEXT, lock_expires REAL, timeout_s INT DEFAULT 30);
    CREATE TABLE IF NOT EXISTS events(ts TEXT, task_id TEXT, agent TEXT, event TEXT, detail TEXT);
    CREATE TABLE IF NOT EXISTS results(task_id TEXT, payload TEXT, synthetic INT DEFAULT 1);
    CREATE TABLE IF NOT EXISTS integrations(name TEXT PRIMARY KEY, availability TEXT, status TEXT,
      auth TEXT, capabilities TEXT, required_config TEXT, test_status TEXT, next_action TEXT, checked TEXT);
    CREATE TABLE IF NOT EXISTS tests(name TEXT PRIMARY KEY, result TEXT, detail TEXT, ts TEXT);
    CREATE TABLE IF NOT EXISTS auth_requests(id INTEGER PRIMARY KEY, service TEXT, action TEXT,
      permission TEXT, instructions TEXT, cost TEXT, affects TEXT, status TEXT DEFAULT 'Open');
    """); c.commit(); return c
def log(c, tid, agent, ev, detail=""):
    c.execute("INSERT INTO events VALUES(?,?,?,?,?)",(now(),tid,agent,ev,detail))
def create(c, tid, title, agent, desc, prio=3, deps=(), key=None, timeout=30, maxr=2):
    key = key or hashlib.sha1(f"{title}|{agent}|{desc}".encode()).hexdigest()[:12]
    try:
        c.execute("""INSERT INTO tasks(task_id,title,agent,description,priority,dependencies,status,created,updated,
                  dedupe_key,timeout_s,max_retries,next_action) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                  (tid,title,agent,desc,prio,json.dumps(list(deps)),"Pending",now(),now(),key,timeout,maxr,"claim"))
        log(c,tid,"Atlas","created",title); c.commit(); return True
    except sqlite3.IntegrityError:
        log(c,tid,"Atlas","duplicate_rejected",key); c.commit(); return False
def reap(c):
    """Recover interrupted work: expired locks go back to Pending (or Failed past retry limit)."""
    n=0
    for r in c.execute("SELECT * FROM tasks WHERE status='In progress' AND lock_expires<?",(time.time(),)).fetchall():
        if r["retry_count"]>=r["max_retries"]:
            c.execute("UPDATE tasks SET status='Failed',error_code='TIMEOUT_RETRIES_EXHAUSTED',lock_owner=NULL,updated=? WHERE task_id=?",(now(),r["task_id"]))
        else:
            c.execute("UPDATE tasks SET status='Pending',retry_count=retry_count+1,lock_owner=NULL,lock_expires=NULL,updated=?,next_action='retry after timeout' WHERE task_id=?",(now(),r["task_id"]))
        log(c,r["task_id"],"Atlas","recovered_stale_lock",f"retry={r['retry_count']+1}"); n+=1
    c.commit(); return n
def claim(c, agent, worker):
    """Atomically claim the highest-priority ready task for an agent."""
    c.commit(); c.execute("BEGIN IMMEDIATE")
    for r in c.execute("SELECT * FROM tasks WHERE agent=? AND status IN('Pending','Assigned') ORDER BY priority,created",(agent,)).fetchall():
        deps=json.loads(r["dependencies"])
        ok=all((c.execute("SELECT status FROM tasks WHERE task_id=?",(d,)).fetchone() or {"status":""})["status"] in("Verified","Completed","Passed") for d in deps)
        if not ok: continue
        c.execute("UPDATE tasks SET status='In progress',lock_owner=?,lock_expires=?,updated=? WHERE task_id=? AND (lock_owner IS NULL)",
                  (worker,time.time()+r["timeout_s"],now(),r["task_id"]))
        log(c,r["task_id"],agent,"claimed",worker); c.commit(); return c.execute("SELECT * FROM tasks WHERE task_id=?",(r["task_id"],)).fetchone()
    c.commit(); return None
def finish(c, tid, status, outcome="", err=None, output=None, cost=0.0):
    c.execute("""UPDATE tasks SET status=?,test_outcome=?,error_code=?,output=?,usage_cost=usage_cost+?,lock_owner=NULL,lock_expires=NULL,
              updated=?,completed=CASE WHEN ? IN('Completed','Verified','Passed') THEN ? ELSE completed END,next_action=NULL WHERE task_id=?""",
              (status,outcome,err,output,cost,now(),status,now(),tid)); c.commit()
