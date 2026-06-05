from fastapi.testclient import TestClient
import main

client = TestClient(main.app)

r1 = client.get("/")
print("GET /", r1.status_code, r1.json())

r2 = client.post("/query", json={"question": "Hello"})
print("POST /query", r2.status_code, r2.json())
