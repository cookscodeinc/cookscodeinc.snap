# yq

YAML processing. See the [Snap Store](https://snapcraft.io/yq).

**Install:**
``` shell
$ ansible-playbook cookscodeinc.snap.yq -K
```

**Uninstall:**
``` shell
$ ansible-playbook cookscodeinc.snap.yq -K -e "yq_state=absent"
```

## Role Variables

| Variable | Type | Description / Choices | Default |
| :--- | :--- | :--- | :--- |
| `yq_state` | str | Snap package state; choices: present, absent | `"present"` |
| `yq_debug` | bool | Display the requested Snap state. | `false` |

Uses the stable channel and strict confinement. Snap must be supported on
the target system. Strict confinement can restrict access to hidden files
and paths outside the user home directory. No additional interfaces or
shell aliases are configured. The shared Snap dependency is retained on removal.
