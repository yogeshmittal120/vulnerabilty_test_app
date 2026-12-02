# SonarQube Vulnerable Demo (Python)

A deliberately insecure FastAPI sample intended for **isolated SonarQube testing only**.
It contains five examples with a suggested risk mix. The labels below are demonstration
expectations, not guaranteed SonarQube severities: the exact issue type, severity, and
whether a rule is enabled depend on your SonarQube edition, analyzer version, and Quality
Profile.

## Included examples

| ID | File / function | Intended issue | Suggested risk | CWE |
|---|---|---|---|---|
| VULN-01 | `app/vulnerable_examples.py` / `get_user_by_name` | SQL injection | Critical | CWE-89 |
| VULN-02 | `...` / `run_diagnostic` | OS command injection via shell | High | CWE-78 |
| VULN-03 | `...` / `read_document` | Path traversal | Medium | CWE-22 |
| VULN-04 | module-level `SERVICE_PASSWORD` | Hard-coded credential | Medium | CWE-798 |
| VULN-05 | `...` / `legacy_checksum` | Weak MD5 digest | Low | CWE-327 |

SonarQube may report some patterns as Security Hotspots, Bugs, or Code Smells rather
than Vulnerabilities. In particular, weak cryptography and credentials can be classified
differently depending on enabled rules and context. Review the rule key and issue type
shown in your SonarQube instance.

## Scan with SonarQube

1. Start your SonarQube server and create a project with key `sonarqube-vulnerable-demo`.
2. Generate a project analysis token in SonarQube.
3. Install a compatible SonarScanner CLI and ensure `sonar-scanner` is on PATH.
4. From this project directory, run:

```bash
sonar-scanner -Dsonar.host.url=http://localhost:9000 -Dsonar.token=YOUR_TOKEN
```

For older SonarQube / scanner versions that do not support `sonar.token`, use the
authentication property documented for your installed version. Do not commit tokens.

## Optional local API run

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

The API is only a demonstration fixture. **Do not run it on a public or shared network.**
Do not send real secrets or sensitive data to it. Remove the project after testing.
