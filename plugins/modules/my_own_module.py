#!/usr/bin/python

# Copyright: (c) 2018, Terry Jones <terry.jones@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: my_own_module

short_description: Creates a text file on the managed node.

version_added: "1.0.0"

description: |
  Creates a text file on the managed (remote) node with specified content.
  If the file already exists and its content differs, it will be overwritten.

options:
    path:
        description:
          - Path to the file to create.
          - Directories in the path are NOT created automatically; ensure the parent
            directory exists on the target.
        type: str
        required: true
    content:
        description:
          - Text content to write into the file.
          - Will be written verbatim (no trailing newline is added unless you include it).
        type: str
        required: true

author:
    - Serger Shirobokov
"""

EXAMPLES = r"""
- name: Create a simple text file
  my_own_module:
    path: /tmp/hello.txt
    content: "Hello from Ansible!"

- name: Create a multi-line config file
  my_own_module:
    path: /etc/myapp/config.ini
    content: |
      [database]
      host = localhost
      port = 5432
"""

RETURN = r"""
path:
    description: The full path of the target file.
    type: str
    returned: always
    sample: '/tmp/hello.txt'

changed:
    description: Indicates whether any change was made to the target file.
    type: bool
    returned: always
"""

import os
from ansible.module_utils.basic import AnsibleModule
from ansible.module_utils._text import to_native


def run_module():
    # define available arguments/parameters a user can pass to the module
    module_args = dict(
        path=dict(type="str", required=True),
        content=dict(type="str", required=True),
    )

    # seed the result dict in the object
    result = dict(changed=False, path="")

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True,
    )

    # if the user is working with this module in only check mode we do not
    # want to make any changes to the environment, just return the current
    # state with no modifications
    if module.check_mode:
        module.exit_json(**result)

    src = module.params["path"]
    body = module.params["content"]

    # Read existing content, if any
    try:
        with open(src, "r") as f:
            existing_content = f.read()
    except FileNotFoundError:
        existing_content = None
    except IOError as e:
        module.fail_json(
            msg="Unable to read existing file %s: %s" % (src, to_native(e)), **result
        )

    # Determine whether we need to write
    if existing_content != body:
        if not os.access(os.path.dirname(src), os.W_OK):
            module.fail_json(
                msg="Directory %s is not writable by the remote user." % os.path.dirname(src),
                **result,
            )
        try:
            # Ensure parent directory exists
            dirname = os.path.dirname(src)
            if dirname and not os.path.exists(dirname):
                os.makedirs(dirname)
            with open(src, "w") as f:
                f.write(body)
            result["changed"] = True
        except IOError as e:
            module.fail_json(
                msg="Unable to write file %s: %s" % (src, to_native(e)), **result
            )

    result["path"] = src
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
