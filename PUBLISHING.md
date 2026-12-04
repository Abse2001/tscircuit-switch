# Publishing checkpoints

Project name selected by Abse: **tscircuit Switch**. Slug: `tscircuit-switch`.
Intended GitHub owner: `Abse2001`; intended tscircuit owner: `abse`.
The tscircuit project exists at https://tscircuit.com/abse/tscircuit-switch; release 1.0.0 was verified after upload. The public GitHub repository is https://github.com/Abse2001/tscircuit-switch.

Keep editable source, pinned dependencies, evidence, dist outputs and validation reports together. Never commit login credentials or node_modules. `dist` is deliberately tracked.

For each engineering increment:

1. Run the relevant native check/build and independent fidelity checks. Preserve failures in reports; a successful build is not a routed-board acceptance.
2. Generate the source ZIP and SHA-256 inventory using `python3 scripts/package_review.py`.
3. Commit source and matching dist outputs together, with a concise change description.
4. Push the GitHub commit and confirm the remote branch SHA matches local HEAD.
5. Push the same source and prebuilt outputs to tscircuit using its verified include-dist/skip-build capability. Verify the uploaded files and build configuration; do not assume the server skipped building.
6. Update the public progress page with the commit, artifacts and remaining hardware blockers.

The existing public progress Site is a separate backup and review destination:
https://abse-handheld-progress.absesoftwaredev.chatgpt.site

No GitHub or tscircuit push is considered complete merely because files exist locally. On authentication failure, retain the local checkpoint and report the exact pending destination.

## Prepared registry files

Run `npm run prepare:registry` after the native build and fidelity checks. This transpiles the unchanged TSX into `dist/index.js`, compares its React element tree against the source, copies the native Circuit JSON (including its diagnostics) to the current CLI path `dist/index/circuit.json`, and records SHA-256 hashes in `dist/registry-preparation.json`.

Verified upstream command: `tsci push index.tsx --include-dist`. The CLI uploads `dist`, sets `skip_cloud_build` in compressed uploads, and calls `package_builds/create_local`. **It can fall back to a cloud build if create_local fails.** Check the actual response and remote build status before claiming compliance. Earlier releases confirmed local builds without a cloud build. The cloud browser displayed the static SVG; interactive WebGPU rendering was unavailable. The interface-audit increment is prepared as release 1.0.3; authenticated publishing uses the official CLI REST sequence.

The generated package previously inherited npm's default ISC field during reconstruction. That field has been removed because a project license has not been selected; this checkpoint does not grant a new license to the design.
