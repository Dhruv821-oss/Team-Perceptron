from database.db import engine, SessionLocal
from database.models import Base
from services.ticket_service import create_ticket, create_ticket_from_frontend

# Create all tables
Base.metadata.create_all(bind=engine)

# Test run
if __name__ == "__main__":
    db = SessionLocal()

    ticket = create_ticket(
        db=db,
        user_id=1,
        description="VPN not connecting on office laptop",
        category="Network",
        priority="High"
    )

    print("Ticket created:", ticket.ticket_id)
    from datetime import datetime
    print(datetime.utcnow())

#for frontend data integration, we can create a new function in ticket_service.py that accepts a dictionary (JSON) from the frontend and then calls the existing create_ticket function. Here's how you can do it:
@app.post("/tickets")
def raise_ticket(ticket: dict, db: Session = Depends(get_db)):
    saved_ticket = create_ticket_from_frontend(db, ticket)
    return {
        "message": "Ticket created",
        "ticket_id": saved_ticket.ticket_id
    }