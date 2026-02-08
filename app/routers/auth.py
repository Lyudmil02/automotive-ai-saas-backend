from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.auth import RegisterRequest, LoginRequest, AuthResponse
from app.services.auth_service import AuthService

from app.services.refresh_token_service import RefreshTokenService
from fastapi import HTTPException, status


router = APIRouter(prefix="/auth", tags=["Auth"])


# -------------------------
# Register
# -------------------------
@router.post("/register", response_model=AuthResponse)
async def register(req: RegisterRequest, db: AsyncSession = Depends(get_db)):
    return await AuthService.register(req, db)


# -------------------------
# Login
# -------------------------
@router.post("/login", response_model=AuthResponse)
async def login(req: LoginRequest, db: AsyncSession = Depends(get_db)):
    return await AuthService.login(req, db)


# -------------------------
# Refresh access token
# -------------------------
@router.post("/refresh", response_model=AuthResponse)
async def refresh(refresh_token: str, db: AsyncSession = Depends(get_db)):
    return await AuthService.refresh(refresh_token, db)


# -------------------------
# Logout (revoke refresh token)
# -------------------------
@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    refresh_token: str,
    db: AsyncSession = Depends(get_db),
):
    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Refresh token is required"
        )

    await RefreshTokenService.revoke_by_token_value(db, refresh_token)



# -------------------------
# /auth/me (requires access token)
# -------------------------
from app.core.dependencies import get_current_user

@router.get("/me")
async def me(user=Depends(get_current_user)):
    return {
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at
    }
