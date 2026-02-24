from sqlalchemy.orm import Session
from database.models import Ticket

def create_ticket(
    db: Session,
    user_id: int,
    description: str,
    category: str,
    priority: str
):
    ticket = Ticket(
        user_id=user_id,
        description=description,
        category=category,
        priority=priority
    )
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket

#NEW FUNCTION: frontend-friendly
def create_ticket_from_frontend(db: Session, ticket_data: dict):
    """
    Accepts ticket data from frontend (JSON)
    """

    return create_ticket(
        db=db,
        user_id=ticket_data["user_id"],
        description=ticket_data["description"],
        category=ticket_data["category"],
        priority=ticket_data["priority"]
    )

def get_resolved_tickets(db: Session):
    return db.query(Ticket).filter(
        Ticket.status == "Resolved"
    ).all()