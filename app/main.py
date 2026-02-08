from fastapi import FastAPI

from app.core.database import engine, Base
from app.routers import auth, automotive

# ВАЖНО — импортваме всички модели, за да се регистрират в Base.metadata
from app.models import user, refresh_token, automotive_report


app = FastAPI(title="AI Backend")


# Автоматично създаване на таблиците при стартиране
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


# Роутери
app.include_router(auth.router)
app.include_router(automotive.router)


@app.get("/")
def root():
    return {"message": "AI Backend is running!"}
