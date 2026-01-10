import os
import platform
import shutil
import sys

import requests

OPENAPI_FILE_NAME = "openapi-generator-cli.jar"


def get_venv_name():
    if hasattr(sys, 'real_prefix'):
        venv_path = sys.prefix
    elif sys.prefix != sys.base_prefix:
        venv_path = sys.prefix
    else:
        return None
    return os.path.basename(venv_path)


def get_venv_filepath(file_name: str) -> str:
    venv_name = get_venv_name() or ".venv"
    if platform.system() == "Windows":
        return os.path.join(venv_name, 'Scripts', file_name)
    else:
        return os.path.join(venv_name, 'bin', file_name)


def download() -> None:
    url = "https://repo1.maven.org/maven2/org/openapitools/openapi-generator-cli/7.18.0/openapi-generator-cli-7.18.0.jar"
    with requests.get(url, stream=True, timeout=100, verify=True) as response:
        response.raise_for_status()
        with open(OPENAPI_FILE_NAME, "wb") as f:
            for chunk in response.iter_content(chunk_size=1024):
                f.write(chunk)

        if platform.system() != "Windows":
            os.chmod(OPENAPI_FILE_NAME, 0o755)
        else:
            os.chmod(OPENAPI_FILE_NAME, 0o777)

        shutil.move(OPENAPI_FILE_NAME, get_venv_filepath(OPENAPI_FILE_NAME))


def init() -> None:
    if not os.path.exists(get_venv_filepath(OPENAPI_FILE_NAME)):
        download()

    print(f"Downloaded {OPENAPI_FILE_NAME}")
