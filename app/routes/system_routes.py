from fastapi import APIRouter, Depends, Body
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.escalation_service import escalate_ticket_service

router = APIRouter(
    prefix="/api/v1/system",
    tags=["System"]
)


@router.post("/escalate")
def escalate_ticket(
    ticket_id: int = Body(...),
    reason: str = Body(...),
    db: Session = Depends(get_db)
):
    """
    Escalate a ticket.
    """

    # TEMP: Hardcoded admin user until authentication implemented
    return escalate_ticket_service(
        db=db,
        ticket_id=ticket_id,
        reason=reason,
        escalated_to=1
    )