from app.models.user import User, UserRole
from fastapi import HTTPException, Depends
from app.core.auth import get_current_user
def role_required(allowed_roles: list):
    def wrapper(user = Depends(get_current_user)):
        if user.role not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="Access denied 🚫"
            )
        return user
    return wrapper