import queue_control as qc


def st():
    return {"settings": {}, "prospects": [
        {"slug": "a", "status": "queued", "queue_rank": 1}, {"slug": "b", "status": "approved_waiting", "queue_rank": 2},
        {"slug": "c", "status": "queued", "queue_rank": 3}, {"slug": "p", "status": "proposed"},
        {"slug": "r", "status": "running"}]}


def rank(s):
    return {p["slug"]: p.get("queue_rank") for p in s["prospects"]}


def test_order_release_hold():
    s = st()
    ch = qc.apply(s, {"updated_at": "t1", "order": ["c", "p", "b"], "release": ["p"], "hold": ["a"]}, "now")
    assert ch and rank(s)["c"] == 1 and rank(s)["p"] == 2 and rank(s)["b"] == 3
    assert [p for p in s["prospects"] if p["slug"] == "a"][0]["status"] == "proposed"
    assert [p for p in s["prospects"] if p["slug"] == "r"][0].get("queue_rank") is None


def test_idempotent_and_left_out_keep_order():
    s = st()
    qc.apply(s, {"updated_at": "t1", "order": ["c"]}, "now")
    assert rank(s)["c"] == 1 and rank(s)["a"] == 2 and rank(s)["b"] == 3
    assert qc.apply(s, {"updated_at": "t1", "order": ["a"]}, "now") == []


def test_hold_approved_keeps_gate():
    s = st()
    qc.apply(s, {"updated_at": "t2", "hold": ["b"]}, "now")
    b = [p for p in s["prospects"] if p["slug"] == "b"][0]
    assert b["status"] == "approved_waiting" and b["queue_rank"] == 900
