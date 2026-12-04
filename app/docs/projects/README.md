# Project Folders

Create one folder here for each project whose requirements, design references, or conventions should be available to the build-brief workflow. Copy [`_template/`](./_template/) and rename the copy to a stable lowercase kebab-case slug, such as `customer-portal`.

The folder name becomes the `project` metadata value used to keep retrieval scoped. Add project-specific overrides and reference documents only inside that project's folder. Do not place shared guidance here; keep shared defaults in the parent `app/docs/` directory.

The repository ignores project folders other than `_template/`. Your local project documents therefore stay out of Git by default. They remain local files and can still be read by the application. Do not store credentials here, and remember that `.gitignore` is not access control.

See [`../README.md`](../README.md) for the document fallback and indexing contract.
