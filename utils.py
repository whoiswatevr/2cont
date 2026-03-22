import time
from itsdangerous import TimestampSigner

SECRET_KEY = "zhak_super_secret"
signer = TimestampSigner(SECRET_KEY)

def create_token(user_id: str):
    ts = str(int(time.time()))
    return signer.sign(f"{user_id}.{ts}").decode()

def verify_token(token: str):
    data = signer.unsign(token, max_age=300).decode() # 5 минут лимит [cite: 165]
    user_id, ts = data.split('.')
    return user_id, int(ts)