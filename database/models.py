from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .db import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    department = Column(String)
    role = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Ticket(Base):
    __tablename__ = "tickets"

    ticket_id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))

    title = Column(String)
    description = Column(Text, nullable=False)
    category = Column(String)
    priority = Column(String)
    status = Column(String, default="Open")

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime)

    user = relationship("User", backref="tickets")
    resolution = relationship("Resolution", back_populates="ticket", uselist=False)

class Resolution(Base):
    __tablename__ = "resolutions"

    resolution_id = Column(Integer, primary_key=True)
    ticket_id = Column(Integer, ForeignKey("tickets.ticket_id"))

    resolution_text = Column(Text, nullable=False)
    resolved_by = Column(Integer, ForeignKey("users.user_id"))
    resolved_at = Column(DateTime, default=datetime.utcnow)

    ticket = relationship("Ticket", back_populates="resolution")

class Feedback(Base):
    __tablename__ = "feedback"

    feedback_id = Column(Integer, primary_key=True)
    ticket_id = Column(Integer, ForeignKey("tickets.ticket_id"))
    resolution_id = Column(Integer, ForeignKey("resolutions.resolution_id"))

    is_helpful = Column(Integer)  # 1 = yes, 0 = no
    feedback_at = Column(DateTime, default=datetime.utcnow)

class Escalation(Base):
    __tablename__ = "escalations"

    escalation_id = Column(Integer, primary_key=True)
    ticket_id = Column(Integer, ForeignKey("tickets.ticket_id"))

    escalation_level = Column(String)
    reason = Column(String)
    escalated_at = Column(DateTime, default=datetime.utcnow)
    escalated_to = Column(Integer, ForeignKey("users.user_id"))

class Notification(Base):
    __tablename__ = "notifications"

    notification_id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    ticket_id = Column(Integer, ForeignKey("tickets.ticket_id"))

    notification_type = Column(String)
    message = Column(Text)
    sent_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String)