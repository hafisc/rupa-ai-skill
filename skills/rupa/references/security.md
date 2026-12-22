# Defensive review by data flow

Map each sensitive record to the actor, permitted action and trust boundary. Use current official framework guidance and [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) for applicable controls. Review only in authorized environments with synthetic data.

| Boundary | Implementation and evidence |
|---|---|
| Accounts | Use established auth and password libraries. Rotate sessions at login, expire them on logout and apply appropriate secure cookie flags and CSRF protections. Check logged-out access. |
| Records | Enforce owner, tenant and role checks server-side on reads and writes. In isolated tests verify a second fixture account cannot see or change the first account's data. |
| Inputs | Validate shape, size, allowed fields and domain constraints. Bind query parameters and escape output for its context. Prefer plain text and vetted sanitizers for rich content. |
| Media | Limit bytes, dimensions and allowed file formats. Verify contents, assign server names and isolate storage. Require permission for private downloads. |
| Requests | Limit resource use and retries. Restrict outbound destinations, cross-origin access and redirects. Tune CSP and other headers to actual resources. |
| Payments | Verify provider signatures with supported libraries and reconcile order, currency and amount server-side. Deduplicate events and test replay using sandbox fixtures. |
| Secrets | Keep secrets in protected server configuration. Redact logs, errors and screenshots. Exclude private responses from shared caches. Minimize personal data and retention. |
| Supply chain | Review new dependency provenance, lockfile changes and install scripts. Run the supported dependency audit when available. Record unresolved advisories and impact. |

Report concrete evidence, impact, fix and residual risk. Block production recommendations on unresolved critical issues. Never certify zero vulnerabilities from a checklist.
