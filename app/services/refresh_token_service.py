# app/services/refresh_token_service.py
import secrets
from datetime import datetime, timedelta

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update

from app.models.refresh_token import RefreshToken


class RefreshTokenService:

    # --------------------------
    # Generate secure refresh token
    # --------------------------
    @staticmethod
    def generate_token() -> str:
        return secrets.token_urlsafe(64)

    # --------------------------------
    # Create refresh token for user
    # --------------------------------
    @staticmethod
    async def create(
        db: AsyncSession,
        user_id: int,
        expires_days: int = 30,
        rotated_from: int | None = None
    ) -> RefreshToken:

        token_value = RefreshTokenService.generate_token()

        expires_at = datetime.utcnow() + timedelta(days=expires_days)

        refresh_token = RefreshToken(
            user_id=user_id,
            token=token_value,
            expires_at=expires_at,
            rotated_from=rotated_from
        )

        db.add(refresh_token)
        await db.commit()
        await db.refresh(refresh_token)

        return refresh_token

    # --------------------------------
    # Validate token (not expired, not revoked)
    # --------------------------------
    @staticmethod
    async def validate(db: AsyncSession, token_value: str) -> RefreshToken | None:
        stmt = select(RefreshToken).where(RefreshToken.token == token_value)
        result = await db.execute(stmt)
        token = result.scalars().first()

        if not token:
            return None

        if token.revoked:
            return None

        if token.expires_at < datetime.utcnow():
            return None

        return token

    # --------------------------------
    # Revoke token (logout single device)
    # --------------------------------
    @staticmethod
    async def revoke(db: AsyncSession, token_id: int):
        stmt = (
            update(RefreshToken)
            .where(RefreshToken.id == token_id)
            .values(revoked=True)
        )
        await db.execute(stmt)
        await db.commit()

    # --------------------------------
    # Revoke all tokens for a user (logout all devices)
    # --------------------------------
    @staticmethod
    async def revoke_all_for_user(db: AsyncSession, user_id: int):
        stmt = (
            update(RefreshToken)
            .where(RefreshToken.user_id == user_id)
            .values(revoked=True)
        )
        await db.execute(stmt)
        await db.commit()

    # --------------------------------
    # Mark token as used (update last_used_at)
    # --------------------------------
    @staticmethod
    async def mark_used(db: AsyncSession, token_id: int):
        stmt = (
            update(RefreshToken)
            .where(RefreshToken.id == token_id)
            .values(last_used_at=datetime.utcnow())
        )
        await db.execute(stmt)
        await db.commit()

    # --------------------------------
    # Get by token value
    # --------------------------------
    @staticmethod
    async def get_by_token(db: AsyncSession, token_value: str) -> RefreshToken | None:
        stmt = select(RefreshToken).where(RefreshToken.token == token_value)
        result = await db.execute(stmt)
        return result.scalars().first()


    # --------------------------------
    # Revoke token by token value (logout)
    # --------------------------------
    @staticmethod
    async def revoke_by_token_value(
        db: AsyncSession,
        token_value: str
    ) -> None:

        token = await RefreshTokenService.get_by_token(db, token_value)

        if not token:
            return

        if token.revoked:
            return

        await RefreshTokenService.revoke(db, token.id)
