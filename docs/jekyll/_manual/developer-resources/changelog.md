---
layout: default
title: "Changelog"
parent: Developer Resources
---

# Changelog workflow

Merged pull requests targeting `develop` create one YAML fragment in
`changelogs/fragments/`. Labels and conventional PR titles determine the
section. Use the `skip-changelog` label for changes that should not appear in
release notes. A repeated run does not create a duplicate fragment.

To add or improve a release note before merging, include a fragment in your
feature branch using a unique descriptive filename. A pull request can use the
skip label if its note is already supplied manually.

Before publishing a new version, synchronize the integration branch, set the
intended version using the existing version workflow, then run:

```bash
make changelog-lint
make changelog
```

Review and commit `changelogs/changelog.yml`, `CHANGELOG.rst` and consumed
fragments as part of the release preparation. For an existing unpublished
version only, use `make changelog CHANGELOG_UPDATE_EXISTING=1`.
Never update an already published version.

`make update-changelog` regenerates release notes from the recorded history
without consuming pending fragments. The main branch workflow validates the
fragments and checks the generated notes against the committed files; it does
not publish or commit release changes. GitHub and Galaxy releases remain
explicit operator actions.
