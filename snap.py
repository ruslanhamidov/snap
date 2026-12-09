from helpers import generate_hash, middleware, check_file
import config, json, sys, os


def snap_help(command):
    ...

def snap_init():
    newpath = config.DIR
    if not os.path.exists(newpath):
        os.makedirs(newpath)

def get_snap_user():
    path = f"{config.DIR}/user.json"
    with open(path, 'r') as f:
        data = json.load(f)
        return data

@middleware
def snap_name(name):
    path = f"{config.DIR}/user.json"
    if check_file(path):
        with open(path, "r+") as f:
            data = json.load(f)
            print(data)
            data['username'] = name
            f.seek(0)
            json.dump(data, f)
            f.truncate()
    else:
        data = {}
        with open(path, "w") as f:
            data['username'] = name
            json.dump(data, f)

@middleware
def snap_email(email):
    path = f"{config.DIR}/user.json"
    if check_file(path):
        with open(path, "r+") as f:
            data = json.load(f)
            data['email'] = email
            f.seek(0)
            json.dump(data, f)
            f.truncate()
    else:
        data = {}
        with open(path, "w") as f:
            data['email'] = email
            json.dump(data, f)

@middleware
def snap_add(file):
    path = f"{config.DIR}/staging.json"
    arr = []
    if check_file(path):
        with open(path, "r+") as f:
            data = json.load(f)
            arr = data['files']
            arr.append(file)
            data['files'] = arr
            f.seek(0)
            json.dump(data, f)
            f.truncate()
    else:
        with open(path, "w") as f:
            data = {}
            arr.append(file)
            data['files'] = arr
            json.dump(data, f)

@middleware
def snap_check_staging():
    path = f"{config.DIR}/staging.json"
    if check_file(path):
        with open(path, "r") as f:
            data = json.load(f)
            for file in data["files"]:
                print(file, end=" ")

@middleware
def snap_commit(message):
    user = f"{config.DIR}/user.json"
    if not os.path.exists(user):
        print('Username and email should be spesified')
        return

    path = f"{config.DIR}/staging.json"
    commit = {}
    if check_file(path):
        with open(path, "r") as f:
            data = json.load(f)
            commit["files"] = data["files"]
            commit["date"] = config.DATE
            commit["message"] = message
            commit["author"] = get_snap_user()["email"]
        os.remove(path)

    with open(f"{config.DIR}/{generate_hash(message)}.json", "w") as f:
        json.dump(commit, f)

if len(sys.argv) < 2:
    sys.exit(1)

command = sys.argv[1]
match command:
    case "init":
        snap_init()
    case "add":
        if len(sys.argv) < 3:
            sys.exit(1)
        snap_add(sys.argv[2])
    case "staging":
        snap_check_staging()
    case "commit":
        if len(sys.argv) < 3:
            sys.exit(1)
        snap_commit(sys.argv[2])
    case "username":
        if len(sys.argv) < 3:
            sys.exit(1)
        snap_name(sys.argv[2])
    case "email":
        if len(sys.argv) < 3:
            sys.exit(1)
        snap_email(sys.argv[2])
    case "help":
        ...
