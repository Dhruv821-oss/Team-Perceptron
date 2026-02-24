from sqlalchemy.orm import Session
from app.models.models import Notification


def send_notification_service(
    db: Session,
    user_id: int,
    ticket_id: int,
    message: str
):
    """
    Log and simulate sending a notification (Email/System).
    """

    notification = Notification(
        user_id=user_id,
        ticket_id=ticket_id,
        notification_type="Email",
        message=message,
        status="Sent"
    )

    db.add(notification)
    db.commit()
    db.refresh(notification)

    return notification