from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.models import Ticket


def get_common_categories_service(db: Session):
    """
    Get count of tickets grouped by category.
    """

    results = db.query(
        Ticket.category,
        func.count(Ticket.ticket_id)
    ).group_by(Ticket.category).all()

    return [
        {"category": category, "count": count}
        for category, count in results
    ]


def get_high_priority_unresolved_service(db: Session):
    """
    Get all high-priority tickets that are not resolved.
    """

    return db.query(Ticket).filter(
        Ticket.priority == "High",
        Ticket.status != "Resolved"
    ).all()