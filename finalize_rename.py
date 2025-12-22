import os


def rename_in_files(root_dir):
    replacements = {
        'Vibengineering': 'Vibengineering',
        'vibengineering': 'vibengineering',
        'Vibe Engineering': 'Vibe Engineering',
        'vibengineering.dev': 'vibengineering.dev',
        'Vibengineering': 'Vibengineering',
    }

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
            # Skip binary files or large files if necessary
            if any(
                file_path.endswith(ext)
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
                ]
            ):
                continue

            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()

                new_content = content
                changed = False
                for old, new in replacements.items():
                    if old in new_content:
                        new_content = new_content.replace(old, new)
                        changed = True

                if changed:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"Updated: {file_path}")
            except Exception as e:
                print(f"Error processing {file_path}: {e}")


if __name__ == "__main__":
    rename_in_files('.')
