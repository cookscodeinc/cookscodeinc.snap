# LSD

Colorful directory listings. See the [Snap Store](https://snapcraft.io/lsd).

**Legacy package:** The stable Snap is version 0.16.0, released August 2, 2019.
Installation requires explicit consent; removal does not. Prefer a maintained
package for security-sensitive use.

**Install:**
``` shell
$ ansible-playbook cookscodeinc.snap.lsd -K -e "lsd_allow_legacy=true"
```

**Uninstall:**
``` shell
$ ansible-playbook cookscodeinc.snap.lsd -K -e "lsd_state=absent"
```

## Role Variables

| Variable | Type | Description / Choices | Default |
| :--- | :--- | :--- | :--- |
| `lsd_state` | str | Snap package state; choices: present, absent | `"present"` |
| `lsd_debug` | bool | Display the requested Snap state. | `false` |
| `lsd_allow_legacy` | bool | Acknowledge the outdated Snap before installation. | `false` |

Uses the stable channel and strict confinement. Snap must be supported on
the target system. Strict confinement can restrict access to hidden files
and paths outside the user home directory. No additional interfaces or
shell aliases are configured. The shared Snap dependency is retained on removal.
