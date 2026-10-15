ARG PYTHON_BASE=python:3.11-slim-bookworm@sha256:0bee7276f83efd4a1ee05bbbf4281d95ed28e079220a9457f25a93e3f1e3c31b
FROM ${PYTHON_BASE}
USER 65534:65534
WORKDIR /worker
COPY --chown=65534:65534 worker.py /worker/worker.py
