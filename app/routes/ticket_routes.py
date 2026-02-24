from fastapi import APIRouter, Depends, status, Body
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.ticket_schema import TicketCreate, TicketResponse
from app.services.ticket_service import (
    create_ticket_service,
    get_ticket_by_id_service,
    get_all_tickets_service
)
from app.services.resolution_service import add_resolution_service
from app.services.feedback_service import add_feedback_service


router = APIRouter(
    prefix="/api/v1/tickets",
    tags=["Tickets"]
)


@router.post(
    "/",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED
)
def create_ticket(
    ticket: TicketCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new IT support ticket.
    """
    # TEMP: Hardcoded user_id until authentication is implemented
    return create_ticket_service(db, user_id=1, ticket_data=ticket)


@router.get("/", response_model=List[TicketResponse])
def get_all_tickets(db: Session = Depends(get_db)):
    """
    Get all tickets.
    """
    return get_all_tickets_service(db)


@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    """
    Get ticket by ID.
    """
    return get_ticket_by_id_service(db, ticket_id)


@router.post("/{ticket_id}/resolution")
def add_resolution(
    ticket_id: int,
    resolution_text: str = Body(...),
    db: Session = Depends(get_db)
):
    """
    Add resolution to a ticket.
    """
    # TEMP: Hardcoded resolved_by user
    return add_resolution_service(
        db,
        ticket_id=ticket_id,
        resolution_text=resolution_text,
        resolved_by=1
    )


@router.post("/{ticket_id}/feedback")
def add_feedback(
    ticket_id: int,
    resolution_id: int = Body(...),
    is_helpful: bool = Body(...),
    db: Session = Depends(get_db)
):
    """
    Add feedback for a resolution.
    """
    return add_feedback_service(
        db,
        ticket_id=ticket_id,
        resolution_id=resolution_id,
        is_helpful=is_helpful
    )