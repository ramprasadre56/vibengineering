import os
import re


def fix_external_renames(root_dir):
    # (prefix, replacement)
    replacements = [
        (r'openhands_aci', 'openhands_aci'),
        (r'openhands_sdk', 'openhands_sdk'),
        (r'openhands_tools', 'openhands_tools'),
        (r'openhands_agent_server', 'openhands_agent_server'),
        (r'vibengineering\.sdk', 'openhands.sdk'),
        (r'vibengineering\.agent_server', 'openhands.agent_server'),
        (r'vibengineering\.tools', 'openhands.tools'),
        (r'from openhands import tools', 'from openhands import tools'),
        (r'from openhands import sdk', 'from openhands import sdk'),
        (r'import vibengineering\.tools', 'import openhands.tools'),
        (r'import vibengineering\.sdk', 'import openhands.sdk'),
        (r'OpenHandsUUID', 'OpenHandsUUID'),
        (r'OpenHandsModel', 'OpenHandsModel'),
    ]

    exclude_dirs = {
        '.git',
        '.venv',
        'node_modules',
        'build',
        'dist',
        '.next',
        '__pycache__',
        'logs',
    }

    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for file in files:
            file_path = os.path.join(root, file)
            # Skip binary files
            if any(
                file_path.lower().endswith(ext)
                for ext in [
                    '.png',
                    '.jpg',
                    '.jpeg',
                    '.gif',
                    '.ico',
                    '.pdf',
                    '.zip',
                    '.tar.gz',
                    '.exe',
                    '.dll',
                    '.so',
                    '.pyc',
                    '.vsix',
                ]
            ):
                continue

            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()

                new_content = content
                changed = False
                for pattern, subst in replacements:
                    if re.search(pattern, new_content):
                        new_content = re.sub(pattern, subst, new_content)
                        changed = True

                if changed:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"Fixed: {file_path}")
            except Exception as e:
                print(f"Error processing {file_path}: {e}")


if __name__ == "__main__":
    fix_external_renames('.')
