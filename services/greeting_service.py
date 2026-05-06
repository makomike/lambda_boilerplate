"""Greeting service layer."""

from models.greeting import Greeting


class GreetingService:
    """Provides greeting-related business logic."""

    def get_greeting(self) -> Greeting:
        return Greeting(message="hello world")
