import os, sys, json, hashlib
from datetime import date

DATE = date.today().strftime("%d-%m-%Y")
DIR = f"{os.getcwd()}/.snap"


def generate_hash(message):
    return hashlib.sha256(f"{DATE + message}".encode()).hexdigest()

def snap_help(command):
    ...

def snap_init():
    newpath = DIR
    if not os.path.exists(newpath):
        os.makedirs(newpath)

def get_snap_user():
    path = f"{DIR}/user.json"
    with open(path, 'r') as f:
        data = json.load(f)
        return data

def snap_name(name):
    if not os.path.exists(DIR):
        return
    path = f"{DIR}/user.json"
    if os.path.isfile(path) and os.path.getsize(path) > 0:
        with open(path, "r+") as f:
            data = json.load(f)
            data['username'] = name
            f.seek(0)
            json.dump(data, f)
    else:
        data = {}
        with open(path, "w") as f:
            data['username'] = name
            json.dump(data, f)

def snap_email(email):
    if not os.path.exists(DIR):
        return
    path = f"{DIR}/user.json"
    if os.path.isfile(path) and os.path.getsize(path) > 0:
        with open(path, "r+") as f:
            data = json.load(f)
            data['email'] = email
            f.seek(0)
            json.dump(data, f)
    else:
        data = {}
        with open(path, "w") as f:
            data['email'] = email
            json.dump(data, f)

def snap_add(file):
    if not os.path.exists(DIR):
        return

    path = f"{DIR}/staging.json"
    arr = []
    if os.path.isfile(path) and os.path.getsize(path) > 0:
        with open(path, "r+") as f:
            data = json.load(f)
            arr = data['files']
            arr.append(file)
            data['files'] = arr
            f.seek(0)
            json.dump(data, f)
    else:
        with open(path, "w") as f:
            data = {}
            arr.append(file)
            data['files'] = arr
            json.dump(data, f)

def snap_check_staging():
    if not os.path.exists(DIR):
        return
    path = f"{DIR}/staging.json"
    if os.path.isfile(path) and os.path.getsize(path) > 0:
        with open(path, "r") as f:
            data = json.load(f)
            for file in data["files"]:
                print(file, end=" ")

def snap_commit(message):
    if not os.path.exists(DIR):
        return
    user = f"{DIR}/user.json"
    if not os.path.exists(user):
        print('Username and email should be spesified')
        return

    path = f"{DIR}/staging.json"
    commit = {}
    if os.path.isfile(path) and os.path.getsize(path) > 0:
        with open(path, "r") as f:
            data = json.load(f)
            commit["files"] = data["files"]
            commit["date"] = DATE
            commit["message"] = message
            commit["author"] = get_snap_user()["email"]
        os.remove(path)

    with open(f"{DIR}/{generate_hash(message)}.json", "w") as f:
        json.dump(commit, f)

command = sys.argv[1]
match command:
    case "init":
        snap_init()
    case "add":
        snap_add(sys.argv[2])
    case "staging":
        snap_check_staging()
    case "commit":
        snap_commit(sys.argv[2])
    case "username":
        snap_name(sys.argv[2])
    case "email":
        snap_email(sys.argv[2])
    case "help":
        ...
