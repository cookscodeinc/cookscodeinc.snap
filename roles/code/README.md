# Visual Studios Code

**Install:**
``` shell
$ ansible-playbook cookscodeinc.snap.code.yml -K
```

**Uninstall:**
``` shell
$ ansible-playbook cookscodeinc.snap.code.yml -K -e "code_state=absent"
```

## Role Variables

| Variable | Type | Description / Choices | Default |
| :--- | :--- | :--- | :--- |
| `code_state` | str | Snap package state.; choices: present, absent | `"present"` |
| `code_debug` | bool | Display the requested Snap state. | `false` |

The existing Snap installation mechanism and dependency are unchanged.
