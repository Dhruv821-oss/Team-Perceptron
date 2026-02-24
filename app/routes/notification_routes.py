from fastapi import APIRouter, Depends, Body
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.notification_service import send_notification_service

router = APIRouter(
    prefix="/api/v1/notifications",
    tags=["Notifications"]
)


@router.post("/")
def send_notification(
    user_id: int = Body(...),
    ticket_id: int = Body(...),
    message: str = Body(...),
    db: Session = Depends(get_db)
):
    """
    Send a notification (simulated email).
    """
    return send_notification_service(
        db=db,
        user_id=user_id,
        ticket_id=ticket_id,
        message=message
    )