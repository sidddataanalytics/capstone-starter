# Container image for running the tests in a clean, repeatable place.
# AS400 analogy: a dedicated subsystem with its own library list, so a
# job behaves the same on every machine.

# Small official Python image.
FROM python:3.12-slim

# Do not write .pyc files; print output straight away.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies first, so Docker can reuse this layer when only
# the code changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Run as an ordinary user, not root (least privilege).
RUN useradd --create-home --uid 10001 appuser \
    && chown appuser:appuser /app
COPY --chown=appuser:appuser . .
USER appuser

# Default command: run the whole test suite. Until the stubs are
# written, this exits with failures; that is expected.
CMD ["python", "-m", "pytest"]
