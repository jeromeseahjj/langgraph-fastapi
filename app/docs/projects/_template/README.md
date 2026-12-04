# Project Folder Starter

Copy this entire folder to a new sibling folder under `app/docs/projects/`, then rename it to a stable lowercase kebab-case project slug.

Before indexing:

1. Replace every bracketed prompt in the guidance files with confirmed project information.
2. For a guidance file with no project-specific rules, delete that file so the shared default in `app/docs/` is used.
3. Put source material in `references/`; remove `.gitkeep` after adding the first file.
4. Keep secrets and credentials out of all documents.

Project files override the matching shared default as a whole file. If you want the shared baseline plus project-specific rules, copy the shared default into this folder first, then edit it. The indexer must exclude `_template/` itself.
