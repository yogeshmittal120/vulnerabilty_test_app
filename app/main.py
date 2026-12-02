"""Intentionally vulnerable demo API. Run locally only; never deploy."""
from fastapi import FastAPI
from app.vulnerable_examples import (
    get_user_by_name,
    run_diagnostic,
    read_document,
    create_access_token,
    legacy_checksum,
)

app = FastAPI(title="SonarQube Vulnerability Demo")

@app.get("/users/{name}")
def user_lookup(name: str):
    return {"result": get_user_by_name(name)}

@app.get("/diagnostic")
def diagnostic(host: str):
    return {"output": run_diagnostic(host)}

@app.get("/documents/{filename}")
def document(filename: str):
    return {"content": read_document(filename)}

@app.get("/demo-token")
def demo_token():
    return {"token": create_access_token("demo-user")}

@app.get("/checksum")
def checksum(value: str):
    return {"checksum": legacy_checksum(value)}
