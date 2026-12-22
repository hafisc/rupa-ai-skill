# Maintainable delivery

Read project instructions, manifests, lockfiles, routes, tests and deployment constraints. Preserve framework conventions and unrelated edits. Reuse existing components, tokens and package manager. For greenfield work select the smallest stack that satisfies rendering, hosting, persistence and expected change. A static page can stay static.

Trace one vertical flow through the screen, state, request, authorization, domain rule and storage. Give each rule a single owner. Keep data contracts explicit. Example: RSVP attendance is an enum, seat limits come from the invitation, decline clears seat count, and one invitation has one current response. Enforce invariants on the server in a transaction and test retries.

- Group feature-specific views, types, API adapter and tests by feature where the framework permits. Extract shared components after repeated use with the same semantics. Keep page composition separate from data access.
- Use semantic names such as GuestSearch and findInvitationsByOwner. Avoid dumping unrelated helpers into common files. Store tokens once. Keep source art separate from build outputs.
- Use typed boundaries or runtime schemas. Avoid passing persistence objects straight to the UI. Add pagination, constraints and indexes appropriate to measured access patterns. Check query counts on lists.
- Prefer reversible migrations. Plan compatible rollout and recovery for breaking changes. Document setup, safe example environment keys, build, checks and hosting steps where needed.
- Review the diff for generated clutter, abandoned dependencies and unrelated formatting. Keep commits scoped with Conventional Commits when requested. Do not publish, deploy or migrate production without authorization.
