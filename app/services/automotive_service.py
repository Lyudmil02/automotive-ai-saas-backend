from sqlalchemy.ext.asyncio import AsyncSession

from app.models.automotive_report import AutomotiveReport
from app.schemas.automotive import AutoAnalyzeRequest, AutoAnalyzeResponse
import json

from app.services.ai_client import call_ai
from app.services.automotive_ai_prompt import build_automotive_prompt
from app.schemas.automotive_ai import AutomotiveAIResponse



from sqlalchemy import select
from app.schemas.automotive import AutoHistoryItem


class AutomotiveService:

    @staticmethod
    async def analyze(
        db: AsyncSession,
        user_id: int,
        req: AutoAnalyzeRequest
    ) -> AutoAnalyzeResponse:

        # --- REAL AI CALL ---
        prompt = build_automotive_prompt(req)

        raw_ai_response = call_ai(prompt)

        try:
            ai_data = json.loads(raw_ai_response)
            ai_result = AutomotiveAIResponse(**ai_data)
        except Exception:
            raise ValueError("AI response could not be parsed or validated")



        report = AutomotiveReport(
            user_id=user_id,
            description=req.description,
            obd_codes=req.obd_codes,
            analysis=ai_result.summary,
            severity=ai_result.severity,
            can_drive=ai_result.can_drive,
            recommendations=ai_result.recommendations,
        )


        db.add(report)
        await db.commit()
        await db.refresh(report)

        return AutoAnalyzeResponse(
            analysis=ai_result.summary,
            severity=ai_result.severity,
            can_drive=ai_result.can_drive,
            recommendations=ai_result.recommendations,
        )

    
    @staticmethod
    async def get_history(
        db: AsyncSession,
        user_id: int
    ) -> list[AutoHistoryItem]:

        stmt = (
            select(AutomotiveReport)
            .where(AutomotiveReport.user_id == user_id)
            .order_by(AutomotiveReport.created_at.desc())
        )

        result = await db.execute(stmt)
        reports = result.scalars().all()

        return [
            AutoHistoryItem(
                id=report.id,
                description=report.description,
                severity=report.severity,
                can_drive=report.can_drive,
                created_at=report.created_at.isoformat(),
            )
            for report in reports
        ]
