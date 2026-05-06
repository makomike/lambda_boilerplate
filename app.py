"""AWS Lambda entrypoint."""

from services.greeting_service import GreetingService
from utils.response import build_response


def lambda_handler(event, context):
    """Return a simple Hello World payload."""
    greeting = GreetingService().get_greeting()
    return build_response(greeting.message)
