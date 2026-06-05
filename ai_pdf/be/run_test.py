from fastapi.testclient import TestClient
import main

client = TestClient(main.app)

resp_get = client.get('/')
print('GET /', resp_get.status_code, resp_get.json())

resp_query = client.post('/query', json={'question': 'Hello'})
print('POST /query', resp_query.status_code, resp_query.json())
