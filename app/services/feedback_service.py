from sqlalchemy.orm import Session
from app.models.models import Feedback


def add_feedback_service(
    db: Session,
    ticket_id: int,
    resolution_id: int,
    is_helpful: bool
):
    """
    Add feedback for a resolution.
    """

    feedback = Feedback(
        ticket_id=ticket_id,
        resolution_id=resolution_id,
        is_helpful=1 if is_helpful else 0
    )

    db.add(feedback)
    db.commit()
    db.refresh(feedback)

    return feedback