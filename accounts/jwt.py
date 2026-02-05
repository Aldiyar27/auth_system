import jwt
from django.conf import settings

SECRET_KEY = settings.SECRET_KEY

def create_token(user_id):
    return jwt.encode({"user_id": user_id}, SECRET_KEY, algorithm="HS256")

def decode_token(token):
    return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
