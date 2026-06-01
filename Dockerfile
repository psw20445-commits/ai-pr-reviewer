FROM python:3.10-slim

WORKDIR /app

# No heavy dependencies needed since we use urllib, 
# but if needed, we could install requests/openai.
# For standard github action speed, keeping it simple.

COPY src/ /app/src/

ENTRYPOINT ["python", "/app/src/review.py"]
