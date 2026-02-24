import jwt
import datetime
from config import Config

from routes.auth_routes import users

def authenticate_user(username, password):
    for user in users:
        if user["username"] == username and user["password"] == password:
            token = jwt.encode(
                {
                    "user_id": user["id"],
                    "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
                },
                Config.SECRET_KEY,
                algorithm="HS256"
            )
            return token
    return None