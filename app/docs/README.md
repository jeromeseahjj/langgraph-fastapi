# Project Knowledge Base

This directory contains the design and project guidance used to prepare build briefs. Shared defaults are versioned in this directory. Project-specific requirements and reference documents belong under `projects/`; those folders are ignored by Git so each user can keep local project material without committing it to this repository.

## Add a project

1. Copy `projects/_template/` to a new folder directly inside `projects/`.
2. Name the new folder with a short, stable slug in lowercase kebab case, for example `my-project`. The folder name is the project's ID for document metadata and retrieval filters.
3. Replace the prompts in `design-guidelines.md` and `project-conventions.md` with the project's own guidance. Remove a file if you do not want a project-specific override.
4. Add project-owned source material under `references/`. Keep each source document in its original form when practical and include useful titles or provenance in the document itself.

Example:

```text
app/docs/
  README.md
  design-guidelines.md
  project-conventions.md
  projects/
    README.md
    _template/
    my-project/
      design-guidelines.md
      project-conventions.md
      references/
        product-requirements.md
```

## Defaults and overrides

The files at the top level of `app/docs/` are shared defaults. For each supported document type, a project file replaces that default for the project when present; if it is absent, the shared default is used. An override is a whole-file replacement, not an automatic merge. To retain default guidance while adding project-specific rules, start from the shared file and edit the copy in the project folder.

The indexer should discover project folders directly under `projects/`, excluding reserved folders such as `_template`. For a selected project, it should build an effective source set from that project's files plus the applicable top-level defaults. It must not ingest sibling project folders. Every indexed chunk, including chunks sourced from a shared default, must carry the selected project slug as its `project` metadata so retrieval can be filtered to that project.

Use at least these metadata fields when indexing:

- `project`: the project folder slug used to scope retrieval.
- `document_type`: for example `design_guidelines`, `project_conventions`, or `reference`.
- `source_path`: the source file path relative to `app/docs/`.
- `content_hash`: a hash of the source content, used to detect unchanged files.

The indexer should update changed documents and remove chunks for deleted documents. The folder layout describes the intended contract; indexing support should only be considered implemented once the loader applies these rules.

## Git and privacy

`projects/` is committed with this README and `_template`, while other direct child folders are ignored by the repository's `.gitignore`. This keeps the workflow visible to contributors while leaving each user's project materials local by default.

Git ignore is an accidental-commit safeguard, not a security boundary. Do not put credentials in these documents. Before publishing an index, logs, backups, or a container image, check whether they contain private project content. If project data is sensitive, enforce the project filter inside the application or MCP server rather than relying on a model or caller to apply it.

## Shared defaults

- [`design-guidelines.md`](design-guidelines.md): shared web and phone accessibility and interaction baseline.
- [`project-conventions.md`](project-conventions.md): shared implementation and workflow conventions. It can be expanded as common conventions are established.
- [`projects/_template/`](projects/_template/): starter folder for adding a local project.
