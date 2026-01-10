# Source - https://stackoverflow.com/a
# Posted by Ben Jeffrey, modified by community. See post 'Timeline' for change history
# Retrieved 2026-01-08, License - CC BY-SA 4.0

import os
import shutil
import subprocess
from pathlib import (
    Path,
    PurePath,
)
from tempfile import TemporaryDirectory


def init_poetry():
    print('Initializing poetry')
    subprocess.run(["poetry", "install", "--no-root"])


def init_pre_commit():
    print('Initializing pre-commit')
    subprocess.run(["poetry", "add", "pre-commit"])
    subprocess.run(["poetry", "run", "pre-commit", "install"])
    subprocess.run(["poetry", "run", "pre-commit", "autoupdate"])


if __name__ == "__main__":
    init_poetry()
    init_pre_commit()
