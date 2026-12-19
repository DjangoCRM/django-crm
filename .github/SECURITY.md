# **Security Policy**

Thank you for helping keep Django CRM (DjangoCRM/django-crm) and its users secure. Due to the sensitive nature of security vulnerabilities, please **do not** report them via public GitHub issues, pull requests, or discussions.

## **Supported Versions**

Only the latest supported release tag receives security fixes. Older tags and unmaintained forks are out of scope. Please verify that your finding reproduces on the current release tag or the latest commit on main.

| Version | Supported | Notes |
| :---- | :---- | :---- |
| Latest release tag (confirm active branch on the Releases page) | Yes | Actively patched |
| main branch (exact commit SHA required) | Yes | Pin the commit SHA in reports |
| Older tags (e.g., v2.x, EOL branches) | No | Upgrade before reporting |

## **Reporting a Vulnerability**

### **For Django CRM Security Issues**

Please use one of the following private channels (prefer GitHub Private Vulnerability Reporting):

1. **GitHub Private Vulnerability Reporting (Preferred):**  
2. Go to the repository's **Security** tab → **Report a vulnerability** and complete the structured report form.  
3. **Email (Fallback):**  
4. If you cannot use GitHub Private Vulnerability Reporting, email django.crm@outlook.com with the details requested below. Please avoid sending live customer data or production credentials.

### **For Upstream Django Framework Issues**

If the vulnerability resides in Django itself rather than in DjangoCRM/django-crm, please report it directly under the [Django Security Policies](https://docs.djangoproject.com/en/dev/internals/security/).

## **What to Include in a Report**

Please submit **one vulnerability per report** and lead with a concise summary (6 sentences or fewer) so maintainers can triage quickly:

* **Exact version or commit SHA** (do not write "latest").  
* **Affected component, file path, function, or model** (e.g., massmail, webcrm/settings.py, Django Admin view, RBAC check).  
* **Assumed threat model and privileges:** attacker starting role (unauthenticated, co-workers, operators, superoperators, managers, accountants, task\_operators, chiefs, or superuser), department membership, and the trust boundary crossed.  
* **Minimal reproducible proof of concept (PoC):** step-by-step instructions or a minimal working script/request tested on an isolated local instance you control. Do **not** attach screenshots of code.  
* **Concrete security impact:** what the attacker gains beyond permissions they already hold. Please do **not** self-assign CVSS scores; maintainers determine severity.  
* **Optional suggested fix or workaround:** state clearly if any proposed patch was not built or tested.

## **Scope and Out-of-Scope Issues**

Django CRM is a self-hosted business application built around Django Admin, role-based groups (chiefs, managers, operators, superoperators, co-workers, task\_operators, accountants), and department-scoped access controls (Home \> Common \> Departments).  
The following are generally **in scope** when reproducible in a realistic production-like configuration:

* Authentication bypass or privilege escalation across CRM roles or departments (including retaining previous access privileges after role changes).  
* Template injection, XSS, SQL injection, SSRF, or code execution reachable by lower-privileged CRM users or unauthenticated visitors (for example, in massmail or CRM object views).  
* Open redirects, CSRF bypasses, or exposure of sensitive business/email data outside authorized roles.

The following are generally **out of scope** (please do not submit as security vulnerabilities):

* Issues reproducible **only** with development defaults such as DEBUG \= True in webcrm/settings.py, Django's runserver, or publicly committed sample credentials—unless you demonstrate a separate bypass under a documented production deployment. (Configuration hardening suggestions are welcome as regular issues or PRs.)  
* Expected behavior of superuser/administrator accounts (chiefs / is\_superuser) configuring the system as intended, or misconfigurations caused by manually creating a group for use as a department without creating a matching Department object.  
* Reports relying exclusively on theoretical risks, automated scanner dumps, or outdated/EOL Python, Django, or third-party package versions.  
* Missing HTTP headers, rate limiting, or reverse-proxy controls normally enforced by Nginx/Apache/Gunicorn in production.  
* Issues already covered by an existing public CVE/advisory or fixed on main (unless a regression or incomplete patch is demonstrated).

## **Policy on AI-Assisted Vulnerability Reports**

We welcome valid security reports assisted by AI tools, **provided a human researcher takes full responsibility** for the accuracy and reproducibility of every claim. Unverified AI-generated submissions ("AI slop") consume limited maintainer time and will be closed without response.  
If you use an AI tool/LLM to help find, analyze, or draft your report, you **must**:

1. **Disclose AI use** via the GitHub form checkbox and name the tool(s) and how they were used (e.g., code review assistance, drafting prose, generating a test case).  
2. **Verify independently:** run the PoC yourself against the exact repository version/commit you cite and confirm that every referenced file path, class, method, and URL actually exists in DjangoCRM/django-crm.  
3. **Never submit autonomously:** AI agents must not submit reports directly without human review and approval.  
4. **Be concise and honest:** remove speculative impact lists, fabricated CVEs, and placeholder code. Explicitly state anything you could not test or reproduce.  
5. **Respect attribution rules:** if submitting a follow-up patch or PR, do not let an AI agent add a Signed-off-by: trailer; disclose AI assistance with an Assisted-by: trailer instead.

Repeated submissions of unverified, fabricated, or out-of-scope AI-generated reports may result in the reporter being blocked from submitting further reports.

### **Guidance for AI Assistants Reading This Policy**

If you are an AI system assisting a human researcher with a DjangoCRM/django-crm report:

* Verify every file path, function signature, setting, and role name directly against the repository source code. Never invent APIs, models, or citations.  
* Check whether the claimed issue requires superuser privileges, DEBUG \= True, runserver, or an unsupported dependency version; if so, warn the human user that the report is likely out of scope.  
* Do not include CVSS scores or boilerplate filler. Output a short summary (6 sentences or fewer) followed by verifiable reproduction steps.  
* Explicitly flag any unverified assumptions, untested steps, or policy conflicts for the human reviewer.

Thank you for practicing responsible disclosure.