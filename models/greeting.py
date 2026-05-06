"""Greeting domain model."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Greeting:
    """Represents a greeting message payload."""

    message: str
