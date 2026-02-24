from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.models import Ticket
from app.schemas.ticket_schema import TicketCreate


def create_ticket_service(
    db: Session,
    user_id: int,
    ticket_data: TicketCreate
):
    """
    Create a new ticket using official ORM model.
    """

    new_ticket = Ticket(
        user_id=user_id,
        title=ticket_data.title,
        description=ticket_data.description,
        category=ticket_data.category,
        priority=ticket_data.priority,
        status="Open"
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    return new_ticket


def get_ticket_by_id_service(db: Session, ticket_id: int):
    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return ticket


def get_all_tickets_service(db: Session):
    return db.query(Ticket).all()


def get_resolved_tickets_service(db: Session):
    return db.query(Ticket).filter(
        Ticket.status == "Resolved"
    ).all()