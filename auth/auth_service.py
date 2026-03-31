import json
import os
import jwt
import datetime
import logging

SECRET_KEY = "this_is_a_very_secure_secret_key_123456789"
AUTH_FILE = "auth/auth_storage.json"
SESSION_FILE = "auth/session.json"


# ---------- UTIL ---------- #

def load_users():
    try:
        if not os.path.exists(AUTH_FILE):
            return []

        with open(AUTH_FILE, "r") as f:
            content = f.read().strip()

            if not content:
                return []  # handle empty file

            return json.loads(content)

    except Exception as e:
        logging.error(f"Load Users Error: {e}")
        return []


def save_users(users):
    with open(AUTH_FILE, "w") as f:
        json.dump(users, f, indent=4)


# ---------- REGISTER ---------- #

def register():
    users = load_users()

    email = input("Enter Email: ")
    password = input("Create Password: ")

    for user in users:
        if user["email"] == email:
            print("User already exists")
            return False

    users.append({
        "email": email,
        "password": password
    })

    save_users(users)

    print("Registration successful")
    return True


# ---------- LOGIN ---------- #

def login():
    users = load_users()

    email = input("Enter Email: ")
    password = input("Enter Password: ")

    for user in users:
        if user["email"] == email and user["password"] == password:

            token = jwt.encode({
                "email": email,
                "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
            }, SECRET_KEY, algorithm="HS256")

            with open(SESSION_FILE, "w") as f:
                json.dump({"token": token}, f)

            print("Login successful")
            return True

    print("Invalid email or password")
    return False


# ---------- VERIFY ---------- #

def verify_session():
    if not os.path.exists(SESSION_FILE):
        return False

    try:
        with open(SESSION_FILE, "r") as f:
            token = json.load(f)["token"]

        jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return True

    except:
        return False
def logout():
    try:
        with open("auth/session.json", "w") as f:
            json.dump({}, f)
        print("Logged out successfully")
    except Exception as e:
        print("Logout error:", e)