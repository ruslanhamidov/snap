import hashlib, os
import config

def middleware(func):

    def inner(*args, **kwargs):
        if not os.path.exists(config.DIR):
            print('folder already exists')
            return
        func(*args, **kwargs)
    return inner

def generate_hash(message):
    return hashlib.sha256(f"{config.DATE + message}".encode()).hexdigest()
