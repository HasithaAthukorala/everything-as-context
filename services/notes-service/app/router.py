"""HTTP layer: unpack the request, call the service, shape the response. Nothing else."""
from dataclasses import asdict

from fastapi import APIRouter, Depends, Header, Request
from pydantic import BaseModel

from .domain import User
from .service import NotesService

router = APIRouter()


class SessionRequest(BaseModel):
    username: str
    password: str


class NoteRequest(BaseModel):
    text: str


def get_service(request: Request) -> NotesService:
    return request.app.state.notes_service


def current_user(
    authorization: str | None = Header(default=None),
    service: NotesService = Depends(get_service),
) -> User:
    token = (authorization or "").removeprefix("Bearer ").strip()
    return service.user_for(token)


@router.get("/healthz")
def healthz():
    return {"status": "ok"}


@router.post("/v1/sessions", status_code=201)
def create_session(body: SessionRequest, service: NotesService = Depends(get_service)):
    token, user = service.log_in(body.username, body.password)
    return {"token": token, "username": user.username, "role": user.role}


@router.post("/v1/notes", status_code=201)
def create_note(
    body: NoteRequest,
    user: User = Depends(current_user),
    service: NotesService = Depends(get_service),
):
    return asdict(service.create_note(user, body.text))


@router.get("/v1/notes")
def list_notes(
    user: User = Depends(current_user),
    service: NotesService = Depends(get_service),
):
    return {"notes": [asdict(note) for note in service.list_notes(user)]}
