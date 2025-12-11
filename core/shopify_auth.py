import jwt
from rest_framework.exceptions import AuthenticationFailed

def verify_session_token(token: str):
    try:
        payload = jwt.decode(token, options={"verify_signature": False})
        return payload
    except Exception:
        raise AuthenticationFailed("Invalid Shopify session token")
