# Python Hello World Lambda

Deposit AWS Lambda function boilerplate written in Python that returns `"hello world"`, with pytest tests, model/service layers, a `utils` package, and local Docker/LocalStack support.

For the future developers, please feel free to enhance the source code for future usage

## Project structure

- `app.py`: Lambda handler (`lambda_handler`)
- `models/`: domain data models
- `services/`: business logic layer
- `utils/`: utility package for shared helper functions
- `tests/`: pytest tests
- `Dockerfile`: builds Lambda container image
- `docker-compose.yml`: LocalStack service definition


## Run tests with pytest

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pytest -q
```

## Build Docker image

```powershell
docker build -t hello-world-lambda:latest .
```

## Test with LocalStack

1. Start LocalStack:

```powershell
docker compose -f docker-compose.localstack.yml up -d --force-recreate
```

2. Install local AWS CLI wrapper (used for create/delete function):

```powershell
pip install awscli-local
```

3. Create Lambda and invoke it (invocation uses `curl`):

```powershell
curl.exe -X POST "http://localhost:8000/2015-03-31/functions/function/invocations" -d "{}"
```

4. Stop LocalStack when done:

```powershell
docker compose -f docker-compose.localstack.yml down
```

If you previously pulled a dev/pro LocalStack image, remove it before starting again:

```powershell
docker image rm localstack/localstack:latest
```
