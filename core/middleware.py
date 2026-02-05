from accounts.models import User
from accounts.jwt import decode_token

class AuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.user = None
        auth_header = request.headers.get("Authorization")
        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split()[1]
            try:
                payload = decode_token(token)  
                user = User.objects.filter(id=payload["user_id"], is_active=True).first()
                if user:
                    request.user = user
            except Exception:
                request.user = None
        else:
            request.user = None

        return self.get_response(request)
