from typing import Annotated
from fastapi import APIRouter, Depends, Response, status
from app.db.health import check_database_health

router = APIRouter(prefix="/health", tags=["health"])

DatabaseHealth = Annotated[bool, Depends(check_database_health)]


@router.get("/live")
async def liveness() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/ready")
async def readiness(
    database_available: DatabaseHealth,
    response: Response,
) -> dict[str, str]:
    if not database_available:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {
            "status": "not_ready",
            "database": "unavailable",
        }

    return {
        "status": "ready",
        "database": "available",
    }
