import requests

def test_sql_injection():
    payload = {"username": "' OR 1=1 --", "password": "anything"}
    r = requests.post("http://127.0.0.1:5000/login", json=payload)

    assert r.status_code == 401

def test_xss():
    payload = {"comment": "<script>alert(1)</script>"}
    r = requests.post("http://127.0.0.1:5000/comment", json=payload)

    assert "<script>" not in r.text