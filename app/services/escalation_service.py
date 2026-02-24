from sqlalchemy.orm import Session
from app.models.models import Escalation


def escalate_ticket_service(
    db: Session,
    ticket_id: int,
    reason: str,
    escalated_to: int
):
    """
    Escalate a ticket.
    """

    escalation = Escalation(
        ticket_id=ticket_id,
        escalation_level="L1",
        reason=reason,
        escalated_to=escalated_to
    )

    db.add(escalation)
    db.commit()
    db.refresh(escalation)

    return escalation