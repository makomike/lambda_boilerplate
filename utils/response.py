"""Response utility helpers."""


def build_response(message: str):
    """Build a Lambda proxy response with a plain text body."""
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": message,
    }


def hello_world_response():
    """Backwards-compatible helper for hello world response."""
    return build_response("hello world")
