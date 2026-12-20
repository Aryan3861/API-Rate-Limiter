from fastapi import APIRouter ,Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models import RequestLog

#adds /stats to every endpoint defined in this router.
router =APIRouter(prefix="/stats",tags=["Analytics"])
@router.get("/overview")
async def overview(db:AsyncSession=Depends(get_db)):
    total=await db.scalar(
        select(func.count(RequestLog.id))
    )
    # Count allowed requests
    allowed=await db.scalar(select(func.count(RequestLog.id)).where(RequestLog.is_allowed==True))
    # Count blocked requests
    blocked=await db.scalar(select(func.count(RequestLog.id)).where(RequestLog.is_allowed==False))

    avg_latency=await db.scalar(select(func.avg(RequestLog.latency_ms)))
    return {
        "total_requests":total or 0,
        "allowed_requests": allowed or 0,
        "blocked_requests": blocked or 0,
        "average_latency_ms": round(avg_latency or 0, 2),
    }

@router.get("/top-ips")
async def top_ips(db:AsyncSession=Depends(get_db)):
    result = await db.execute(
        select(
            RequestLog.client_ip,
            func.count(RequestLog.id).label("request_count"),
        )
        .group_by(RequestLog.client_ip)
        .order_by(func.count(RequestLog.id).desc())
        .limit(10)
    )
    return [
        {"ip":ip,"request_count":count}
        for ip,count in result.all()
    ]

