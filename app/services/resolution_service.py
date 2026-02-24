from sqlalchemy.orm import Session
from app.models.models import Resolution


def add_resolution_service(
    db: Session,
    ticket_id: int,
    resolution_text: str,
    resolved_by: int
):
    """
    Add resolution to a ticket.
    """

    resolution = Resolution(
        ticket_id=ticket_id,
        resolution_text=resolution_text,
        resolved_by=resolved_by
    )

    db.add(resolution)
    db.commit()
    db.refresh(resolution)

    return resolution