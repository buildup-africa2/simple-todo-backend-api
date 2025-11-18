import json
from fastapi import FastAPI

app = FastAPI(title="Todo Backend API", version="1.0.0")

@app.get("/home")
def home():
    return "This is the home page of the Todo Backend API."

@app.post("/register")
def register_user(name, email, password, confirm_password):
    # Placeholder for user registration logic

    if password != confirm_password:
        return {"error": "Passwords do not match."}
    data = {
        "name": name,
        "email": email,
        "password": password
    }
    print("Registering user:", data)
    write_to_db(data)
    return {"message": f"User {name} registered successfully."}

@app.get("/users")
def get_all_users():
    users = read_from_db()
    return users

def write_to_db(new_data):
    with open('db.json', 'r+') as f:
        try:
            db_data = json.load(f)
        except json.JSONDecodeError:
            db_data = []
        db_data.append(new_data)
        f.seek(0)
        json.dump(db_data, f, indent=4)

def read_from_db():
    with open('db.json', 'r') as f:
        try:
            db_data = json.load(f)
        except json.JSONDecodeError:
            db_data = []
    return db_data
