from fastapi import FastAPI
from app.database import Base, engine

# Import all models so SQLAlchemy registers them
from app.models import models

# Import routers
from app.routes import (
    ticket_routes,
    recommendation_routes,
    notification_routes,
    system_routes,
    admin_routes
)

app = FastAPI(
    title="IT Ticket Resolution System",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(ticket_routes.router)
app.include_router(recommendation_routes.router)
app.include_router(notification_routes.router)
app.include_router(system_routes.router)
app.include_router(admin_routes.router)


@app.get("/")
def root():
    return {"message": "Backend is running successfully"}