from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.schemas.automotive import AutoAnalyzeRequest, AutoAnalyzeResponse
from app.services.automotive_service import AutomotiveService

from typing import List
from app.schemas.automotive import AutoHistoryItem

router = APIRouter(prefix="/auto", tags=["Automotive"])


@router.post("/analyze", response_model=AutoAnalyzeResponse)
async def analyze_auto_issue(
    req: AutoAnalyzeRequest,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user),
):
    return await AutomotiveService.analyze(
        db=db,
        user_id=user.id,
        req=req
    )

@router.get("/history", response_model=List[AutoHistoryItem])
async def auto_history(
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user),
):
    return await AutomotiveService.get_history(
        db=db,
        user_id=user.id
    )

