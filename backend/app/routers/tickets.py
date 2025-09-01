# backend/app/routers/tickets.py
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from typing import List
from jose import jwt
from app.db import get_db
from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate, TicketOut, TicketUpdate
from app.core.config import settings

router = APIRouter(prefix="/tickets", tags=["tickets"])

def current_user_id(req: Request) -> int:
    auth = req.headers.get("authorization", "")
    if not auth.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="No token")
    token = auth.split()[1]
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
        return int(payload["sub"])  # type: ignore[arg-type]
    except Exception:
        raise HTTPException(status_code=401, detail="Token inválido")

@router.get("/", response_model=List[TicketOut])
def list_tickets(db: Session = Depends(get_db)):
    return db.query(Ticket).order_by(Ticket.id.desc()).all()

@router.post("/", response_model=TicketOut)
def create_ticket(body: TicketCreate, req: Request, db: Session = Depends(get_db)):
    user_id = current_user_id(req)
    data = body.model_dump()
    t = Ticket(
        title=data["title"],
        description=data["description"],
        priority=data["priority"],
        status=data["status"],
        created_by=user_id,
        assigned_to=data.get("assigned_to"),
    )
    db.add(t)
    db.commit()
    db.refresh(t)
    return t

@router.patch("/{ticket_id}", response_model=TicketOut)
def update_ticket(ticket_id: int, body: TicketUpdate, req: Request, db: Session = Depends(get_db)):
    _ = current_user_id(req)  # si luego hacés RBAC, ya lo tenés
    t = db.get(Ticket, ticket_id)
    if not t:
        raise HTTPException(status_code=404, detail="Ticket no encontrado")
    changes = body.model_dump(exclude_unset=True)
    for k, v in changes.items():
        setattr(t, k, v)
    db.commit()
    db.refresh(t)
    return t
