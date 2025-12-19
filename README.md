markdown
# 🛡️ SecurePipe - CI/CD Security Pipeline

**Developer**: OYANOGBEZINA DANIEL  
**Project Type**: DevSecOps Automation  
**Status**: ✅ Production Ready

---

## 🎯 Overview

SecurePipe is an automated security testing pipeline that integrates multiple security scanning tools into a CI/CD workflow. It catches vulnerabilities BEFORE they reach production through automated scanning on every commit.

## ✨ Features

- **🔐 Secret Detection** - Detects hardcoded credentials, API keys, tokens
- **🐛 Code Security Analysis** - Identifies OWASP Top 10 vulnerabilities
- **📦 Dependency Scanning** - Checks for vulnerable libraries (CVE database)
- **🐳 Container Security** - Scans Docker images for misconfigurations
- **📊 Automated Reporting** - Generates professional HTML security reports
- **⚖️ Policy Enforcement** - Blocks deployments with critical issues

## 🛠️ Security Tools Integrated

| Tool | Purpose | Detects |
|------|---------|---------|
| **Custom Scanner** | Secret detection | API keys, passwords, tokens |
| **Gitleaks** | Git secret scanning | Credentials in commit history |
| **Bandit** | Python SAST | SQL injection, XSS, command injection |
| **Semgrep** | Multi-language SAST | Security anti-patterns |
| **Safety** | Dependency checker | Known CVEs in packages |
| **Trivy** | Container scanner | Image vulnerabilities |

## 🚀 Quick Start

### Local Testing

bash
# Clone repository
git clone https://github.com/YOUR-USERNAME/securepipe.git
cd securepipe

# Install dependencies
pip3 install bandit safety semgrep

# Run secret scanner
python3 scripts/scan_secrets.py

# Run code scanner
bandit -r vulnerable-app/

# Generate report
python3 scripts/generate_report.py

# View report
xdg-open reports/security-report.html


### GitHub Actions

Pipeline runs automatically on:
- ✅ Every push to `main` or `develop`
- ✅ Every pull request
- ✅ Daily at 2 AM UTC (scheduled)
- ✅ Manual trigger (workflow_dispatch)

## 📊 Pipeline Stages


┌─────────────────────────────────────────────────┐
│  Stage 1: Secret Scanning                      │
│  - Custom regex patterns                       │
│  - Gitleaks for git history                    │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│  Stage 2: Code Security Analysis               │
│  - Bandit (Python)                             │
│  - Semgrep (Multi-language)                    │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│  Stage 3: Dependency Scanning                  │
│  - Safety (Python packages)                    │
│  - CVE database lookup                         │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│  Stage 4: Container Scanning                   │
│  - Trivy (Docker images)                       │
│  - Base image vulnerabilities                  │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│  Stage 5: Report Generation                    │
│  - Aggregate all findings                      │
│  - Generate HTML report                        │
│  - Security gate enforcement                   │
└─────────────────────────────────────────────────┘


## 🔐 Vulnerable Test Application

The `vulnerable-app/` directory contains an **intentionally vulnerable** Flask application for testing the pipeline:

**Vulnerabilities Included**:
1. ❌ Hardcoded secrets (API keys, passwords)
2. ❌ SQL Injection
3. ❌ Cross-Site Scripting (XSS)
4. ❌ Command Injection
5. ❌ Insecure Deserialization
6. ❌ Path Traversal
7. ❌ Weak Cryptography (MD5)
8. ❌ Debug mode enabled
9. ❌ Outdated dependencies with CVEs
10. ❌ Insecure Docker configuration

**⚠️ WARNING**: NEVER deploy this application to production!

## 📈 Results

**Test Scan Results**:
- **Secrets Found**: 3 critical
- **Code Vulnerabilities**: 8+ issues
- **Vulnerable Dependencies**: 6 packages
- **Container Issues**: 12+ vulnerabilities
- **Total Scan Time**: ~2 minutes

## 🎓 Skills Demonstrated

- ✅ DevSecOps pipeline implementation
- ✅ CI/CD automation with GitHub Actions
- ✅ Multiple security tool integration
- ✅ Python scripting and automation
- ✅ YAML workflow configuration
- ✅ Security report generation
- ✅ Policy-as-code enforcement
- ✅ Container security best practices

## 📁 Project Structure


securepipe/
├── .github/workflows/
│   └── security-scan.yml      # Main CI/CD pipeline
├── vulnerable-app/
│   ├── app.py                 # Vulnerable test application
│   ├── requirements.txt       # Outdated dependencies
│   └── Dockerfile            # Insecure container config
├── scripts/
│   ├── scan_secrets.py       # Custom secret scanner
│   └── generate_report.py    # HTML report generator
├── reports/                  # Auto-generated reports
├── security-tools/          # Tool configurations
└── README.md



## 🔧 Configuration

### Bandit Configuration

Create `security-tools/bandit-config.yml` to customize Python scanning:

yaml
skips: []
exclude_dirs:
  - /test/
  - /venv/


### Custom Secret Patterns

Edit `scripts/scan_secrets.py` to add custom regex patterns for your organization's secret formats.

## 📊 Viewing Reports

### GitHub Actions Artifacts

1. Go to **Actions** tab in GitHub
2. Click on latest workflow run
3. Download **security-report-html** artifact
4. Extract and open `security-report.html`

### Local Reports

bash
# Generate report locally
python3 scripts/generate_report.py

# Open in browser
xdg-open reports/security-report.html


## 🚦 Security Gate

Pipeline **FAILS** the build if:
- ✅ Any secrets detected
- ✅ Critical vulnerabilities in dependencies
- ✅ High-severity code issues found

To adjust security gate policy, edit `.github/workflows/security-scan.yml`:

yaml
- name: Security Gate Check
  run: |
    # Customize failure conditions here
    if [ "$SECRET_COUNT" -gt 0 ]; then
      exit 1
    fi


## 🔄 Best Practices Implemented

1. **Shift-Left Security** - Catch issues early in development
2. **Automated Scanning** - No manual security reviews needed
3. **Continuous Monitoring** - Daily scheduled scans
4. **Policy Enforcement** - Automated security gates
5. **Comprehensive Coverage** - Multiple tool types (SAST, SCA, secrets)
6. **Clear Reporting** - Visual HTML reports with severity ratings

## 💼 Real-World Applications

- **Pre-Deployment Validation** - Ensure code security before production
- **Compliance Auditing** - Generate security reports for auditors
- **Developer Training** - Immediate feedback on security issues
- **Supply Chain Security** - Monitor dependency vulnerabilities
- **Continuous Compliance** - Automated security policy enforcement

## 📈 Metrics

- **Pipeline Runtime**: ~2-3 minutes
- **Tools Integrated**: 6 security scanners
- **Vulnerability Coverage**: OWASP Top 10 + more
- **Supported Languages**: Python (extensible to others)
- **False Positive Rate**: Low (multiple tools cross-validate)

## 🚀 Future Enhancements

- [ ] DAST (Dynamic Application Security Testing)
- [ ] Infrastructure-as-Code scanning (Terraform, CloudFormation)
- [ ] License compliance checking
- [ ] Integration with Jira for automated ticket creation
- [ ] Slack/Discord notifications for critical findings
- [ ] Trend analysis and security metrics dashboard
- [ ] Multi-language support (JavaScript, Java, Go)

## 🤝 Contributing

This is a portfolio project by **OYANOGBEZINA DANIEL**. Feedback and suggestions welcome!

## 📄 License

Open source - Educational purposes

## 🙏 Acknowledgments

- **OWASP** - Security testing methodologies
- **GitHub Actions** - CI/CD platform
- **Security Tool Maintainers** - Bandit, Safety, Trivy, Gitleaks, Semgrep

---

**Built with ❤️ and a passion for secure software development**

*Project 7 of 6-Month Cybersecurity Roadmap*
