# Htop

**Install:**
``` shell
$ ansible-playbook cookscodeinc.snap.htop.yml -K
```

**Uninstall:**
``` shell
$ ansible-playbook cookscodeinc.snap.htop.yml -K -e "htop_state=absent"
```

## Role Variables

| Variable | Type | Description / Choices | Default |
| :--- | :--- | :--- | :--- |
| `htop_state` | str | Snap package state.; choices: present, absent | `"present"` |
| `htop_debug` | bool | Display the requested Snap state. | `false` |

The existing Snap installation mechanism and dependency are unchanged.
