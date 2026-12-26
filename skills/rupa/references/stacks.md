# Stack-specific implementation map

Use the row for the actual project. Inspect the lockfile, entry points, deployment target and existing tests. Confirm version-sensitive APIs in the project's official documentation. The paths below are illustrative. Keep established conventions. Prefer feature names from the domain and thin routes over generic helper layers.

## Web

| Stack | Structure and state | Errors and tests | Deployment check |
|---|---|---|---|
| Plain HTML, CSS and JavaScript | Separate data and calculation from drawing, keep one source of state, write text with textContent, version the stored data | Test the calculation alone, reload, two open tabs, full or blocked storage and a damaged backup file | Open the real file or address on a phone. Installing and offline use need HTTPS and a tested update path |
| React | Keep feature components and hooks together, derive local view state and let the data layer own server state | Handle async errors explicitly, test keyboard and retries with the existing component harness | Check bundler base path and route fallback on refresh |
| Next.js | Honor the existing router, keep data and secrets server-side, isolate interactive client entries | Test route boundaries, loading and cache isolation across users | Verify dynamic routes and image processing match the host runtime before choosing export |
| Vue | Keep named single-file components and composables near features, share only cross-view state | Test emits, slots and failed actions using the installed harness | Check history base, asset paths and server rewrites |
| Nuxt | Follow pages, composables and server conventions for installed version, scope request state | Test hydration, route failure and unauthorized server requests | Verify server adapter or prerender coverage and private runtime config |
| SvelteKit | Use route loaders and actions at the correct trust boundary, avoid mutable request globals | Test form actions with and without client enhancement | Match adapter to host and test direct paths |
| Astro | Use layouts and content components, hydrate only interactive islands | Test rendered HTML, image resolution and islands without scripts | Verify static output or server adapter for dynamic endpoints |

## Services

| Stack | Boundary and state | Error and test focus | Deployment |
|---|---|---|---|
| Laravel | Routes, thin controllers, Form Requests, policies, Eloquent transactions | Feature tests for denied access, validation and rollback | Verify PHP/extensions, public document root, writable storage, queue and scheduler availability |
| NestJS | Domain modules, DTO validation, guards and injectable services | Map failures with filters, test guards and representative API flows | Validate environment and graceful shutdown |
| Express | Route modules, validation, service ownership and centralized error middleware | Verify async errors for the installed version, exercise actual HTTP responses | Restrict proxy trust and verify process restart |
| Django | Apps by domain, forms or serializers, scoped querysets and atomic writes | Test permissions, CSRF and migration behavior | Check deployment settings, allowed hosts, static files and WSGI/ASGI service |
| FastAPI | Routers, input/output models, request-scoped dependencies and sessions | Test invalid payloads, response field filtering and cleanup | Verify ASGI lifecycle, worker model and database pool |
| Spring Boot | Feature packages, controller DTOs, service transactions and repositories | Map exceptions to safe responses, test validation and authorization in integration | Check profiles, health endpoints, resource limits and migrations |

## Native and cross-platform

| Stack | Structure and state | Recovery and tests | Delivery |
|---|---|---|---|
| Flutter | Feature widgets and repositories, use the app's state mechanism | Model loading/error/data, widget tests for scaling and navigation | Validate platform manifests and release builds |
| React Native | Screens with hooks and adapters, keep platform differences explicit | Exercise offline, keyboard, back and accessibility roles on devices | Check native module compatibility and release bundles |
| Expo | Respect existing router and app config, keep server secrets off devices | Test deep links, permission denial and native dependencies in matching build | Verify build profiles and update compatibility |
| SwiftUI | Feature views, explicit state ownership and cancellable tasks | Test Dynamic Type, VoiceOver, background transitions and errors | Confirm target availability, entitlements and signing |
| Jetpack Compose | Feature composables, hoisted state and lifecycle-aware view models | Test semantics, system back, rotation and process recreation | Verify SDK constraints, release shrinking and permissions |

For shared hosting confirm actual PHP or Node support, build location, database access, writable paths and background jobs. A static frontend cannot perform trusted payment processing. Never expose server keys to compensate for missing runtime support. Compare operational burden before adding a second service. Keep destructive migrations and production releases separately authorized.
