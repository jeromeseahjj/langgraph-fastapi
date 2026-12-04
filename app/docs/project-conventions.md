# Project Conventions

This file is the shared fallback for projects that do not have their own `project-conventions.md` under `app/docs/projects/<project-slug>/`. Apply it when preparing a build brief and when handing work to an implementation agent. Project-specific conventions replace this entire file when present; copy this file into a project folder first if the project needs these defaults plus additional rules.

## Turn requirements into project details

Use the user's requirements and the existing repository as the source of truth. Populate required project details in the build brief instead of passing unresolved template fields downstream.

- **Project name:** use the name the user gives. If they give no name, propose a concise working name derived from the product's purpose. Mark it as a recommendation or assumption; do not imply that the user approved it or that it is an established brand.
- **Purpose and summary:** describe the requested user value in plain language. Do not add features that are not supported by the requirements.
- **Target users and platforms:** include only those the requirements establish. If the target platform is unclear, recommend an appropriate scope and explain why. Distinguish a responsive web app from an installable native iOS or Android app.
- **Technical choices:** preserve the stack and architecture of an existing repository. For a greenfield project, recommend the smallest reasonable stack that meets the requirements, explain the main tradeoff, and avoid adding dependencies without a clear need. Keep the choice open when it does not materially affect the first version.
- **Missing details:** use a sensible, low-risk default and record it as an assumption. Ask a blocking question only when multiple plausible choices would materially change scope, user experience, data handling, security, or architecture. Prefer a short recommendation with its rationale over a list of unexplained options.
- **Conflicts:** follow explicit user requirements over these defaults. Identify conflicts between requirements or repository constraints and document the chosen resolution or ask for clarification when it blocks reliable work.

Recommendations are not approvals. Keep the distinction visible in the brief, and do not invent official project names, brand identity, legal obligations, product facts, or user research.

## Repository and implementation

- Inspect the repository before proposing changes. Follow its existing language, frameworks, folder structure, naming, formatting, and component patterns when they are suitable.
- For an existing product, make the smallest coherent change that satisfies the brief. Avoid replacing working architecture or unrelated files to match a preferred stack or style.
- For a greenfield project, organize code around the product's main screens, flows, and reusable components. Keep repeated design values and behaviors consistent; avoid abstractions that do not serve a real repeated need.
- Keep requirements, implementation decisions, and acceptance checks traceable. Preserve requirement and acceptance-criterion IDs from the build brief in implementation notes or review evidence when practical.
- Treat the build brief as the feature-level source of intent. Treat repository documentation and project-specific guidance as constraints. If they disagree, surface the conflict rather than silently discarding one.
- Implement meaningful loading, empty, success, and error states for asynchronous or data-driven flows. Include recovery actions when a user can reasonably recover.
- Use accessible semantics and controls appropriate to the target platform. Follow `design-guidelines.md` as the shared accessibility and interaction baseline unless project-specific guidance adds stricter requirements.

## Data, integrations, and security

- Use only the integrations, data sources, and persistence behavior required by the brief. Do not invent external services or send user data to a provider without an explicit requirement.
- Keep credentials and private values out of source code, documentation, logs, prompts, and committed example data. Use environment configuration and provide a clearly named placeholder in examples when needed.
- Validate untrusted input at system boundaries. Handle integration failures with a useful user-facing state and avoid exposing secrets or internal diagnostic details.
- Follow project-specific privacy, retention, and access-control requirements. If these requirements are absent but the requested feature handles sensitive data, record the risk and ask for a decision when it affects the design.
- Do not copy private project documents, credentials, or retrieved source content into another project's context. Preserve source attribution when retrieved documents inform a requirement.

## Skills and tools

- When a build brief selects a skill, load and follow the full skill instructions at the supplied path. A retrieved excerpt or skill name alone is not a substitute for reading the skill.
- Use the tools and verification approach appropriate to the task and repository. Do not claim a check was run unless it was run, and report important checks that remain unverified.
- Prefer existing project scripts and established workflows. Do not add a new toolchain merely to perform a one-off check unless the requirement justifies it.

## Handoff expectations

The build brief or handoff should provide enough information for implementation without making up project facts. Include:

- the project title, purpose, target users, and supported surfaces;
- prioritized user stories and observable acceptance criteria;
- applicable design and project conventions, plus retrieved source references;
- explicit constraints, recommendations, assumptions, and unresolved blocking questions;
- relevant implementation skills and how acceptance criteria should be verified.

If the project name or a technical choice was inferred, label it as proposed. If a decision materially changes the product or architecture and cannot be safely inferred, leave it as a blocking question instead of silently choosing.
