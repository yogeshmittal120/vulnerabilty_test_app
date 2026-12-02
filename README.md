# SonarQube Community Build – Python Security Test Lab

This repository contains five intentionally insecure Python fixtures for isolated
static-analysis testing. **Do not deploy this app or use real credentials.**

## Test cases

| ID | Rule key | Pattern | Lab priority |
|---|---|---|---|
| TEST-01 | `python:S2068` | Hard-coded synthetic credential | Medium |
| TEST-02 | `python:S2053` | Password hash without unpredictable salt | High |
| TEST-03 | `python:S2115` | Database connection without secure password | Critical |
| TEST-04 | `python:S4830` | TLS certificate verification disabled | High |
| TEST-05 | `python:S5527` | TLS hostname verification disabled | High |

The priorities above are test-manifest labels, **not SonarQube-assigned severities**.
S2068 is a Security Hotspot, not a Vulnerability. Actual rule availability, issue
classification, and severity depend on your installed Python analyzer and active
Quality Profile. See `vulnerability-manifest.json`.

## Before scanning

1. In SonarQube, open **Rules** and select **Python**.
2. Search each rule key above and confirm it exists in your installed analyzer.
3. Open the Python Quality Profile assigned to this project and confirm the rules are active.
4. Confirm the scanner analyzes the `app` directory.

If a rule is missing or inactive, SonarQube cannot report that test pattern as an issue.

## Scan (Git Bash / UCRT64)

Create the project using key `sonarqube-vulnerable-demo`, generate a project analysis token,
and run from the repository root:

```bash
export SONAR_HOST_URL="http://localhost:9000"
export SONAR_TOKEN="YOUR_PROJECT_TOKEN"
sonar-scanner -Dsonar.host.url="$SONAR_HOST_URL" -Dsonar.token="$SONAR_TOKEN"
```

Do not commit the token. Use the authentication syntax supported by your installed scanner.

## Review results

After analysis completes, inspect both:
- **Issues** filtered to Security / Vulnerabilities
- **Security Hotspots**

A hotspot requires manual review and is not automatically a confirmed vulnerability.
If an expected item is absent, check the rule is active, Python analysis ran, and the
file containing the pattern was indexed.

## Documentation

- [Python analysis – Community Build](https://docs.sonarsource.com/sonarqube-community-build/analyzing-source-code/languages/python)
- [SonarScanner for Python](https://docs.sonarsource.com/sonarqube-community-build/analyzing-source-code/scanners/sonarscanner-for-python)
- [Security Hotspots](https://docs.sonarsource.com/sonarqube-community-build/user-guide/security-hotspots)
