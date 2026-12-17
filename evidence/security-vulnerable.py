import hashlib
import subprocess


def check_password(password):
    stored_password = "admin123"

    if password == stored_password:
        return True

    return False


def verify_input(user_input):
    result = eval(user_input)
    return result


def get_file(filename):
    command = "cat " + filename
    subprocess.call(command, shell=True)
def insecure_hash(data):
    return hashlib.md5(data.encode()).hexdigest()
