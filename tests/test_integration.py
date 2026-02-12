from fastapi.testclient import TestClient
from main import app
from database import Base, engine, SessionLocal

client = TestClient(app)

# Подготовка тестовой базы
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

def test_create_task():
    response = client.post("/tasks/", json={"title": "Test Task"})
    assert response.status_code == 200
    assert response.json()["title"] == "Test Task"

def test_list_tasks():
    client.post("/tasks/", json={"title": "Another Task"})
    response = client.get("/tasks/")
    assert response.status_code == 200
    assert len(response.json()) >= 1

def test_read_task_success():
    response_create = client.post("/tasks/", json={"title": "Read Task"})
    task_id = response_create.json()["id"]
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["id"] == task_id

def test_read_task_not_found():
    response = client.get("/tasks/9999")
    assert response.status_code == 404

def test_add_multiple_tasks():
    titles = ["Task1", "Task2", "Task3"]
    for t in titles:
        client.post("/tasks/", json={"title": t})
    response = client.get("/tasks/")
    assert all(t in [task["title"] for task in response.json()] for t in titles)
