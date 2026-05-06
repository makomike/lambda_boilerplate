FROM public.ecr.aws/lambda/python:3.12

COPY requirements.txt ${LAMBDA_TASK_ROOT}/requirements.txt
RUN if [ -s "${LAMBDA_TASK_ROOT}/requirements.txt" ]; then \
      pip install --no-cache-dir -r "${LAMBDA_TASK_ROOT}/requirements.txt"; \
    fi

COPY app.py ${LAMBDA_TASK_ROOT}/app.py
COPY utils ${LAMBDA_TASK_ROOT}/utils

CMD [ "app.lambda_handler" ]
