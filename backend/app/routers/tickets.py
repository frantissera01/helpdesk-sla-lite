from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from typing import List
from app.db import get_db
from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate, TicketOut, TicketUpdate
from app.core.config import settings
from jose import jwt


router = APIRouter(prefix="/tickets", tags=["tickets"])


# (Auth mínima basada en token para el starter)
def current_user_id(req: Request) -> int:
auth = req.headers.get("authorization", "")
if not auth.startswith("Bearer "):
raise HTTPException(status_code=401, detail="No token")
token = auth.split()[1]
payload = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
return int(payload["sub"]) # type: ignore


@router.get("/", response_model=List[TicketOut])
def list_tickets(db: Session = Depends(get_db)):
return db.query(Ticket).order_by(Ticket.id.desc()).all()


@router.post("/", response_model=TicketOut)
def create_ticket(body: TicketCreate, db: Session = Depends(get_db), req: Request = None):
user_id = current_user_id(req)
t = Ticket(title=body.title, description=body.description, priority=body.priority, status=body.status, created_by=user_id, assigned_to=body.assigned_to)
db.add(t)
db.commit()
db.refresh(t)
return t


@router.get("/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
t = db.get(Ticket, ticket_id)
if not t:
raise HTTPException(status_code=404, detail="Ticket no encontrado")
return t


@router.patch("/{ticket_id}", response_model=TicketOut)
def update_ticket(ticket_id: int, body: TicketUpdate, db: Session = Depends(get_db)):
t = db.get(Ticket, ticket_id)
if not t:
raise HTTPException(status_code=404, detail="Ticket no encontrado")
data = body.model_dump(exclude_unset=True)
for k, v in data.items():
setattr(t, k, v)
db.commit()
db.refresh(t)
return t