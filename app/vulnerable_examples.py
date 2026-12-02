"""Intentional insecure fixtures for SonarQube Community Build rule testing.

For isolated static-analysis testing only. Do not deploy or use real credentials.
"""
import hashlib
import ssl

# TEST-01 | python:S2068 | Security Hotspot: hard-coded credential.
# Synthetic placeholder only; never use a real password.
password = "DemoOnly-NotARealCredential-123"


def password_hash_without_salt(raw_password: str) -> str:
    """TEST-02 | python:S2053 | Hashes should include an unpredictable salt."""
    return hashlib.sha256(raw_password.encode("utf-8")).hexdigest()


def connect_to_database_without_password():
    """TEST-03 | python:S2115 | Database connection has no secure password."""
    # Static-analysis fixture only; this connection is not executed by the API.
    import pymysql
    return pymysql.connect(
        host="127.0.0.1",
        user="demo_user",
        password="",
        database="demo",
    )


def tls_context_without_certificate_verification():
    """TEST-04 | python:S4830 | Server certificates should be verified."""
    return ssl._create_unverified_context()


def tls_context_without_hostname_verification():
    """TEST-05 | python:S5527 | Server hostnames should be verified."""
    context = ssl.create_default_context()
    context.check_hostname = False
    return context
