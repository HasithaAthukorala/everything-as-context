"""Use cases. Knows nothing about HTTP."""
import secrets

from .domain import InvalidCredentials, InvalidNote, NotAuthenticated, Note, User
from .repository import NotesRepository

# Demo users only: username -> (password, role). Never put real credentials here.
DEMO_USERS = {
    "member": ("member-demo", "member"),
    "admin": ("admin-demo", "admin"),
}
MAX_NOTE_LENGTH = 500


class NotesService:
    def __init__(self, repository: NotesRepository):
        self._repository = repository
        self._sessions: dict[str, User] = {}

    def log_in(self, username: str, password: str) -> tuple[str, User]:
        entry = DEMO_USERS.get(username)
        if entry is None or not secrets.compare_digest(entry[0], password):
            raise InvalidCredentials()
        user = User(username=username, role=entry[1])
        token = secrets.token_urlsafe(24)
        self._sessions[token] = user
        return token, user

    def user_for(self, token: str | None) -> User:
        user = self._sessions.get(token or "")
        if user is None:
            raise NotAuthenticated()
        return user

    def create_note(self, user: User, text: str) -> Note:
        text = text.strip()
        if not text or len(text) > MAX_NOTE_LENGTH:
            raise InvalidNote()
        return self._repository.add(owner=user.username, text=text)

    def list_notes(self, user: User) -> list[Note]:
        """Members see their own notes; admins see everyone's."""
        owner = None if user.role == "admin" else user.username
        return self._repository.list(owner=owner)
