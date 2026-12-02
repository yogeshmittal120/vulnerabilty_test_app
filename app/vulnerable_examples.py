"""Five intentionally insecure examples for static-analysis testing.

These functions are deliberately unsafe. Do not expose this application to a network.
"""
import hashlib
import os
import sqlite3
import subprocess
from pathlib import Path

# VULN-04 | Expected risk: MEDIUM | Hard-coded credential
# Demo-only value; intentionally placed in source to test secret detection.
SERVICE_PASSWORD = "DemoPassword-ChangeMe-123!"


def get_user_by_name(name: str):
    """VULN-01 | Expected risk: CRITICAL | SQL injection (CWE-89)."""
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (name TEXT)")
    # Intentionally unsafe: untrusted input is concatenated into SQL.
    query = "SELECT name FROM users WHERE name = '" + name + "'"
    return connection.execute(query).fetchall()


def run_diagnostic(host: str):
    """VULN-02 | Expected risk: HIGH | OS command injection (CWE-78)."""
    # Intentionally unsafe: untrusted input is passed to a shell.
    command = "ping -c 1 " + host
    return subprocess.check_output(command, shell=True, text=True)


def read_document(filename: str):
    """VULN-03 | Expected risk: MEDIUM | Path traversal (CWE-22)."""
    # Intentionally unsafe: filename is not constrained to the documents directory.
    document_path = Path("documents") / filename
    return document_path.read_text(encoding="utf-8")


def create_access_token(user_id: str):
    """Returns a demo token using a weak digest.

    VULN-05 | Expected risk: LOW | Weak cryptographic hash (CWE-327).
    """
    # Intentionally weak algorithm for a security-scanning demonstration.
    return hashlib.md5((user_id + SERVICE_PASSWORD).encode()).hexdigest()
