from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.services.user_service import UserService
from app.services.refresh_token_service import RefreshTokenService
from app.core.security import hash_password, verify_password, create_access_token
from app.schemas.auth import RegisterRequest, LoginRequest, AuthResponse


class AuthService:

    @staticmethod
    async def register(req: RegisterRequest, db: AsyncSession) -> AuthResponse:
        # check if email exists
        existing_user = await UserService.get_user_by_email(db, req.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

        # hash password
        hashed = hash_password(req.password)

        # create user
        user = await UserService.create_user(
            db=db,
            name=req.name,
            email=req.email,
            password_hash=hashed
        )

        # create access token
        access_token = create_access_token({"sub": str(user.id)})

        # create refresh token in DB
        # в register()
        refresh_token_obj = await RefreshTokenService.create(
            db=db,
            user_id=user.id,
        )


        return AuthResponse(
            access_token=access_token,
            refresh_token=refresh_token_obj.token,
        )

    @staticmethod
    async def login(req: LoginRequest, db: AsyncSession) -> AuthResponse:
        user = await UserService.get_user_by_email(db, req.email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        if not verify_password(req.password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        access_token = create_access_token({"sub": str(user.id)})

        # в login()
        refresh_token_obj = await RefreshTokenService.create(
            db=db,
            user_id=user.id,
        )


        return AuthResponse(
            access_token=access_token,
            refresh_token=refresh_token_obj.token,
        )

    @staticmethod
    async def refresh(refresh_token: str, db: AsyncSession) -> AuthResponse:
        # USE validate() – ТОВА Е МЕТОДЪТ, КОЙТО ИМАШ
        token_obj = await RefreshTokenService.validate(db, refresh_token)
        if not token_obj:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired refresh token"
            )

        user = await UserService.get_user_by_id(db, token_obj.user_id)


        # generate new access token
        new_access = create_access_token({"sub": str(user.id)})

        # 1) revoke old refresh token
        await RefreshTokenService.revoke(db, token_obj.id)

        # 2) create new refresh token (rotation)
        new_refresh_token_obj = await RefreshTokenService.create(
            db=db,
            user_id=user.id,
            rotated_from=token_obj.id
        )

        return AuthResponse(
            access_token=new_access,
            refresh_token=new_refresh_token_obj.token,
        )

