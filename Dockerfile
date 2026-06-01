FROM python:3.10-slim

LABEL maintainer="psw20445 <psw20445@gmail.com>"
LABEL repository="https://github.com/psw20445-commits/ai-pr-reviewer"

WORKDIR /app

# No heavy dependencies needed since we use urllib, 
# but if needed, we could install requests/openai.
# For standard github action speed, keeping it simple.

COPY src/ /app/src/

ENTRYPOINT ["python", "/app/src/review.py"]
