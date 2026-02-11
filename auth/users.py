import hashlib

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

# فقط Admin این فایل را تغییر می‌دهد
USERS = {
    "ali": hash_password("1234"),
    "reza": hash_password("gold2025"),
    "parham": hash_password("xaupower"),
}
