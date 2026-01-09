# Source - https://stackoverflow.com/a
# Posted by Ben Jeffrey, modified by community. See post 'Timeline' for change history
# Retrieved 2026-01-08, License - CC BY-SA 4.0

import os
import shutil
from pathlib import Path, PurePath
from tempfile import TemporaryDirectory


def move_directory_contents_direct(src: PurePath, dst: PurePath) -> Path:
    src_path = Path(src)
    dst_path = Path(dst)

    if not src_path.exists() or not src_path.is_dir():
        raise ValueError(f"Source directory does not exist: {src_path}")

    dst_path.mkdir(parents=True, exist_ok=True)

    for item in os.listdir(src_path):
        if item == '__pycache__' or item.endswith('.pyc'):
            continue

        item_src = src_path / item
        item_dst = dst_path / item

        if item_dst.exists():
            if item_dst.is_dir():
                shutil.rmtree(item_dst, ignore_errors=True)
            else:
                try:
                    os.remove(item_dst)
                except PermissionError:
                    os.chmod(item_dst, 0o777)  # Даем права на запись
                    os.remove(item_dst)

        shutil.move(str(item_src), str(item_dst))

    return src_path


if __name__ == "__main__":
    if "{{ cookiecutter.use_current_directory }}".lower() == "y":
        src = Path.cwd()
        move_directory_contents_direct(src, src.parent)

