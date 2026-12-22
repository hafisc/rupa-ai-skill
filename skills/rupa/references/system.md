# Generate a project-specific design system

Inspect existing theme files and component usage first. Extend the existing source of truth. For a one-off page a few semantic variables may suffice. For a growing product build the following artifacts using its own stack. Preserve platform conventions.

1. Inventory recurring decisions on two representative screens. Identify the densest and the most visually expressive state. Remove arbitrary near-duplicates only when they share semantics.
2. Define primitives for the project's palette, type families and measures, spacing intervals, radii, borders, elevation and motion. Choose values by content and brand. Define breakpoints where content fails. Derive semantic roles rather than hard-coding raw colors in components.
3. Map roles such as surface, raised surface, readable text, secondary text, action, on-action, boundary, focus, success, warning and danger. Document compatible pairs in each supported theme. In dark mode retest contrast and hierarchy independently. Do not introduce a second theme without a reason.
4. Write a token file in the existing format. Map semantic roles to primitives and components to roles. Keep one source for design and code. Export platform formats only when needed. For CSS prefer custom properties and theme overrides. For native stacks use platform theme objects and scalable text roles.
5. Define a component contract with purpose, anatomy, variant, density, slots, accessible name, keyboard behavior, content limits and state transitions. Prefer composition to unrelated boolean flags.
6. Demonstrate the hardest state in an existing preview route or component harness. Include long text, unavailable media, focus, pressed, disabled, error, pending and recovery where applicable. Compare across widths and themes. Give the system a maintenance owner in existing docs.

## Worked contract

An order row contains identity, amount, status and a details action. Align currency digits on wide screens. On narrow screens keep order and amount on the first line with a visible status below. Reserve a focus indicator around the link. Present pending and failed updates as text alongside a retry when safe. Test long names, refunds, multiple currencies, zoom and activation by keyboard. Use the same semantic status mapping in detail and list views.

## Drift checks

Search for duplicate tokens, circular references and hard-coded exceptions. Test computed token values under every theme. Document the reason for exceptions and keep them local. If a change alters public component APIs or meaning, list consumers, migration steps and regression checks.
