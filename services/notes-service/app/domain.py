"""Plain data types and errors. No HTTP or storage imports here."""
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    username: str
    role: str  # "member" or "admin"


@dataclass(frozen=True)
class Note:
    id: int
    owner: str
    text: str
    created_at: str


class InvalidCredentials(Exception):
    pass


class NotAuthenticated(Exception):
    pass


class InvalidNote(Exception):
    pass
