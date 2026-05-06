from app import lambda_handler
from services.greeting_service import GreetingService

def test_lambda_handler_returns_hello_world():
    result = lambda_handler({}, {})

    assert result["statusCode"] == 200
    assert result["body"] == "hello world"


def test_greeting_service_returns_greeting_model():
    greeting = GreetingService().get_greeting()

    assert greeting.message == "hello world"
