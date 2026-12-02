"""Minimal FastAPI wrapper for the SonarQube security test fixtures.

The insecure functions are deliberately not called by default.
Do not deploy this demonstration application.
"""
from fastapi import FastAPI

app = FastAPI(title="SonarQube Community Build Security Lab")


@app.get("/health")
def health():
    return {"status": "ok"}
