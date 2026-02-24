from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.analytics_service import (
    get_common_categories_service,
    get_high_priority_unresolved_service
)

router = APIRouter(
    prefix="/api/v1/admin",
    tags=["Admin"]
)


@router.get("/analytics/common-issues")
def common_issues(db: Session = Depends(get_db)):
    return get_common_categories_service(db)


@router.get("/analytics/high-priority")
def high_priority_unresolved(db: Session = Depends(get_db)):
    return get_high_priority_unresolved_service(db)