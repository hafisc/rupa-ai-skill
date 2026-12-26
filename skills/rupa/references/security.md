# Security from the first requirement

Most breaches in small products are ordinary: a missing owner check, a key in the repository, an old dependency, an error page that talks too much. This module closes those deliberately. It cannot prove that nothing is left. Report what was tested, what was not and what remains.

Work only on the user's own project in a local or authorized test environment with invented data. Payments use sandbox mode. Active attacks on live systems are outside this skill.

## 1 Model it before building

Take the people and permissions table from the [PRD](prd.md). For each sensitive action write one line in docs/SECURITY.md:

| Action | Who may | What could go wrong | Control | Proof |
|---|---|---|---|---|
| Cancel a booking | Its owner, studio admin | Member changes the id and cancels someone else's | Owner check in the query | Test: member B gets 404 and the row is unchanged |

Ask four questions of every feature. What if the person lies about who they are? What if they change the id, price or role in the request? What if they send it twice, or a thousand times? What if the provider is down or its message is forged?

## 2 Build the control with the feature

Categories follow the [OWASP Top 10:2025](https://owasp.org/Top10/2025/0x00_2025-Introduction/). Use the framework's own mechanism before writing one.

| Risk | Do this | Prove it |
|---|---|---|
| Access control | Deny by default. Check owner, tenant and role on the server for every read and write, scoped inside the query. Hidden buttons are not a control | A second account and a logged-out request both fail, for pages, API, files and exports |
| Requests sent for you | Allow-list outbound hosts, block private addresses, limit redirects | A link to an internal address is refused |
| Configuration | Debug off, default accounts gone, storage private, directory listing off. Send CSP, HSTS, nosniff, frame-ancestors and Referrer-Policy. Narrow CORS to known origins | Read the response headers of the production build |
| Supply chain | Commit the lockfile, install from it, few dependencies, pinned CI actions, review install scripts | The package manager's audit, run and read |
| Secrets and encryption | Secrets in server configuration only. TLS everywhere. Passwords through the framework's Argon2id or bcrypt hasher. Never invent encryption | Search the built client bundle and git history for keys |
| Injection | Bound parameters, output escaping by context, a vetted sanitizer for rich text, no shell strings from input | Quotes, tags and template syntax come back as plain text |
| Design | Limit attempts, amounts and quantities. Recompute price and stock on the server inside a transaction | Two buyers and one seat give one booking |
| Sign-in | A maintained library, same answer for unknown email and wrong password, limited attempts, new session on login, single-use reset links, Secure HttpOnly SameSite cookies, MFA for admins | Old session is dead after logout and password change |
| Integrity | Verify signatures on payment callbacks and updates. Match amount, currency and order. Handle each event once | Forged and repeated callbacks change nothing |
| Logs and alerts | Record sign-in failures, denied access and money events without passwords, tokens or full personal data | Trigger one and find it |
| Errors | Fail closed. A timeout during a permission or payment check means no. Show a reference number, keep detail on the server | Break the provider and look at the screen and the data |

**Uploads:** allow-list types by content, limit size and dimensions, generate the file name, store outside the public folder, serve downloads through a permission check. Treat SVG as code.

**AI features:** treat model output and fetched pages as untrusted input. Give the model the user's permissions and no more. Confirm before it sends, pays or deletes. Limit cost per person.

**Personal data:** collect less, set a deletion date, offer export and deletion. In Indonesia check the obligations of UU PDP (Law 27 of 2022) with someone qualified.

### When there is no server

An app that keeps everything on one device has no accounts to protect, but it still has risks. Cover these and mark the rest of the table as not applicable.

- Text a person types or imports is never turned into HTML. Prove it with a name such as `<img src=x onerror=alert(1)>` on every screen, message and export.
- Check a backup file before it replaces anything: size, shape, types and ranges. A bad file leaves the current data as it was.
- Say plainly that the data lives on this device and what deletes it. Offer an export, and ask before a restore or a full delete.
- A lock screen inside the page is only a curtain. Do not call it security.
- Nothing in the files is secret. A key found there belongs on a server.

## 3 Mobile additions

An installed app is in the hands of the person attacking it. Nothing in the bundle is secret, and the server repeats every check. Use the eight groups of [OWASP MASVS](https://mas.owasp.org/MASVS/) as the checklist.

- Tokens go in Keychain or Keystore-backed storage, never plain preferences or AsyncStorage. Keep them short-lived and revocable.
- Exclude sensitive screens from app switcher previews, notifications, backups and logs.
- Validate every deep link and incoming intent like a public URL. A link must not perform an action without confirmation.
- Export no component that does not need it. Restrict WebViews to known content, with no native bridge for remote pages.
- Biometrics unlock a stored key. A yes or no result alone can be faked.
- Release builds have debugging off, HTTPS only and minimal permissions, asked at the moment of use.

## 4 Scan and test

Run `python3 scripts/scan_security.py PROJECT` from the skill folder. It reads tracked files and new files git does not ignore, and reports rule, file and line, never the matched value. It finds common patterns only: committed keys, disabled checks, raw HTML, assembled SQL, open CORS, tokens in web storage, debug settings. A finding is a place to look. A clean report means those patterns are absent, nothing more.

Then run what the stack provides: dependency audit, framework deploy check, linter security rules. Add the "Prove it" column as normal automated tests, so a later change cannot quietly remove a control.

If a real secret was committed, removing the line is not enough because history keeps it. Tell the owner to rotate it, then clean up.

## 5 Gate and report

Release is blocked by any of these: a cross-account read or write, a secret in the repository or client, an exploitable injection, an unauthenticated admin or payment path, a known critical vulnerability that is reachable.

Report in this shape: what was tested and how, findings with impact and fix, retest result, what was not tested, and what remains with an owner. For products holding money, health or children's data, recommend an independent test before launch. Never write "aman 100%" or "no vulnerabilities".
