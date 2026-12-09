FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY heat.py .
COPY tests/ tests/
ENTRYPOINT ["python", "heat.py"]
CMD ["--input", "/input/config.json", "--output", "/output"]
