from pydantic import BaseModel
from typing import Optional
from app.models.ticket import Priority, Status


class TicketBase(BaseModel):
    title: str
    description: str
    priority: Priority = Priority.medium
    status: Status = Status.open
    assigned_to: Optional[int] = None


class TicketCreate(TicketBase):
    pass


class TicketUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    priority: Priority | None = None
    status: Status | None = None
    assigned_to: int | None = None


class TicketOut(TicketBase):
    id: int
    created_by: int

class Config:
    from_attributes = True