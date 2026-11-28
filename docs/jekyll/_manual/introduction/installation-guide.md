---
layout: default
title: "Installation Guide"
nav_order: 1
parent: Introduction
---
## Installation Guide for snap (Linux)

Install the collection from Ansible Galaxy:

```bash
ansible-galaxy collection install cookscodeinc.snap
```

Use the new fully qualified collection names in your playbooks:

```yaml
roles:
  - "cookscodeinc.snap.code"
  - "cookscodeinc.snap.htop"
```

The initial migration release retains its dependencies on `jcook3701.pkgs`
and `jcook3701.utils`. Ansible Galaxy resolves these dependencies automatically.

Existing `jcook3701.snap` installations remain available under the original
namespace. Update your collection requirements and role references explicitly
when you are ready to migrate.
