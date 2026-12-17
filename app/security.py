import ast
import hashlib
import os
from pathlib import Path


def check_password(password):
    stored_password = os.environ.get("APP_PASSWORD")

    if not stored_password:
        raise RuntimeError("APP_PASSWORD is not configured")

    return password == stored_password


def verify_input(user_input):
    return ast.literal_eval(user_input)


def get_file(filename):
    base_dir = (Path(__file__).resolve().parent / "data").resolve()
    target = (base_dir / filename).resolve()

    if not target.is_relative_to(base_dir):
        raise ValueError("Invalid file path")

    if not target.is_file():
        raise FileNotFoundError(target)

    return target.read_text(encoding="utf-8")


def secure_hash(data):
    return hashlib.sha256(data.encode("utf-8")).hexdigest()
