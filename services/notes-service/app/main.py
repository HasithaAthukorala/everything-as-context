import os

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .domain import InvalidCredentials, InvalidNote, NotAuthenticated
from .repository import NotesRepository
from .router import router
from .service import NotesService

ERRORS = {
    InvalidCredentials: (401, "invalid_credentials"),
    NotAuthenticated: (401, "not_authenticated"),
    InvalidNote: (400, "invalid_note"),
}


def create_app(db_path: str | None = None) -> FastAPI:
    app = FastAPI(title="notes-service", version="1.0.0")
    repository = NotesRepository(db_path or os.environ.get("NOTES_DB", ":memory:"))
    app.state.notes_service = NotesService(repository)
    app.include_router(router)

    for error, (status, code) in ERRORS.items():
        def handler(_: Request, __: Exception, status=status, code=code):
            return JSONResponse(status_code=status, content={"error": code})
        app.add_exception_handler(error, handler)

    return app


app = create_app()
