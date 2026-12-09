"""Section-10 team validation, run locally. External steps are clearly labelled LOCAL STUBS
(synthetic data only). Nothing here proves a real n8n / AI provider / Supabase connection."""
import json, os, sys, time, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import taskqueue as q

def stub_ai(text, fail=False):
    if fail: raise RuntimeError("SIMULATED_PROVIDER_FAILURE")
    t=time.time(); urgent=bool(re.search(r"urgent|asap|today",text,re.I))
    return {"stub":True,"category":"scheduling","urgency":"high" if urgent else "low","summary":text[:40]}, round((time.time()-t)*1000,2)

def run_agent(c, agent, worker, fn):
    t=q.claim(c,agent,worker)
    if not t: return None
    try:
        out=fn(t); q.finish(c,t["task_id"],"Completed","ok",output=out); q.log(c,t["task_id"],agent,"completed",out); return t["task_id"]
    except Exception as e:
        code=str(e)[:60]; r=c.execute("SELECT retry_count,max_retries FROM tasks WHERE task_id=?",(t["task_id"],)).fetchone()
        if r["retry_count"]<r["max_retries"]:
            c.execute("UPDATE tasks SET status='Pending',retry_count=retry_count+1,error_code=?,lock_owner=NULL,lock_expires=NULL,updated=? WHERE task_id=?",(code,q.now(),t["task_id"])); c.commit()
            q.log(c,t["task_id"],agent,"retry_scheduled",code)
        else:
            q.finish(c,t["task_id"],"Failed","error",err=code); q.log(c,t["task_id"],agent,"failed",code)
        return t["task_id"]

def scenario(c, run, inject_fail=False, interrupt=False):
    p=f"{run}-"; msg="URGENT: synthetic client asks to reschedule visit today"
    q.create(c,p+"01","Create integration test assignment","Atlas","Create + hand off",1,[],key=p+"k1")
    q.create(c,p+"02","Run synthetic n8n-style workflow (stub)","Nexus","Classify synthetic message via stub AI, store in local DB",2,[p+"01"],key=p+"k2",timeout=1 if interrupt else 30)
    q.create(c,p+"03","Verify stored response","Vera","Independent check of stored result",2,[p+"02"],key=p+"k3")
    q.create(c,p+"04","Security checks","Sentinel","No creds in outputs; synthetic-only",3,[p+"02"],key=p+"k4")
    q.create(c,p+"05","Update cost register","Ledger","Record usage ($0)",3,[p+"02"],key=p+"k5")
    q.create(c,p+"06","Update project status","Scribe","Refresh status",4,[p+"03",p+"04",p+"05"],key=p+"k6")
    dup=q.create(c,p+"01b","Create integration test assignment","Atlas","Create + hand off",1,[],key=p+"k1")  # must be rejected
    run_agent(c,"Atlas","atlas-w1",lambda t:"assignment created")
    if interrupt:  # worker claims then dies without finishing
        t=q.claim(c,"Nexus","nexus-w-DEAD"); time.sleep(1.2); n=q.reap(c)
    state={"fail":inject_fail}
    def nexus(t):
        f=state["fail"]; state["fail"]=False  # transient: succeeds on retry
        res,ms=stub_ai(msg,fail=f)
        c.execute("INSERT INTO results VALUES(?,?,1)",(t["task_id"],json.dumps(res))); c.commit(); return f"stored stub result in {ms}ms"
    for _ in range(4):
        if run_agent(c,"Nexus","nexus-w1",nexus) and c.execute("SELECT status FROM tasks WHERE task_id=?",(p+"02",)).fetchone()[0]=="Completed": break
    def vera(t):
        r=c.execute("SELECT payload FROM results WHERE task_id=?",(p+"02",)).fetchone(); d=json.loads(r[0])
        assert d["urgency"]=="high" and d["category"]=="scheduling","BAD_RESULT"; return "result validated"
    def sentinel(t):
        blob=json.dumps([dict(r) for r in c.execute("SELECT * FROM tasks")])
        assert not re.search(r"sk-[A-Za-z0-9]{10,}|Bearer ",blob),"CREDENTIAL_LEAK"; return "no credential patterns"
    run_agent(c,"Vera","vera-w1",vera); run_agent(c,"Sentinel","sent-w1",sentinel)
    run_agent(c,"Ledger","led-w1",lambda t:"cost $0.00 recorded"); run_agent(c,"Scribe","scr-w1",lambda t:"status updated")
    ok=all(c.execute("SELECT status FROM tasks WHERE task_id=?",(p+str(i).zfill(2),)).fetchone()[0]=="Completed" for i in range(1,7))
    c.execute("UPDATE tasks SET status=? WHERE task_id=?",("Verified" if ok else "Failed",p+"01")); c.commit()
    return ok, (not dup)

def main():
    if os.path.exists(q.DB): os.remove(q.DB)
    c=q.init(); T=lambda n,r,d: c.execute("INSERT OR REPLACE INTO tests VALUES(?,?,?,?)",(n,r,d,q.now()))
    ok,duprej=scenario(c,"R1"); T("Pipeline: normal run (12 steps, local stubs)","PASS" if ok else "FAIL","6 agent tasks completed via claim/dependency order")
    T("Duplicate prevention","PASS" if duprej else "FAIL","identical assignment rejected by dedupe key")
    ok2,_=scenario(c,"R2",inject_fail=True); rc=c.execute("SELECT retry_count FROM tasks WHERE task_id='R2-02'").fetchone()[0]
    T("Simulated failure + retry","PASS" if ok2 and rc==1 else "FAIL",f"transient provider failure retried (retry_count={rc})")
    ok3,_=scenario(c,"R3",interrupt=True); rc3=c.execute("SELECT retry_count FROM tasks WHERE task_id='R3-02'").fetchone()[0]
    T("Interrupted assignment recovery","PASS" if ok3 and rc3>=1 else "FAIL",f"dead worker lock expired, task re-queued (retry_count={rc3})")
    ev=c.execute("SELECT count(*) FROM events WHERE event='recovered_stale_lock'").fetchone()[0]; T("Execution timeout / lock expiry","PASS" if ev else "FAIL",f"{ev} stale lock reaped")
    c.commit(); print("results:"); [print(" ",dict(r)) for r in c.execute("SELECT name,result,detail FROM tests")]
if __name__=="__main__": main()
