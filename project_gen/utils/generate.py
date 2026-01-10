import os
import pathlib
import shutil
from pathlib import Path

import toml

from project_gen.utils.download import (
    get_venv_filepath,
    OPENAPI_FILE_NAME,
)
from .utils import run_command


def generate_api(package_name: str, swagger_url: str, templates: str | None = None) -> None:
    templates = templates or str(Path(__file__).parents[1] / "templates" / "python")
    command = ["java", "-jar", get_venv_filepath(OPENAPI_FILE_NAME), "generate", "-i", swagger_url, "-g", "python",
               "-o", package_name, "--library", "asyncio", "--package-name", f"{package_name}", "--skip-validate-spec"]
    if templates:
        command.extend(["-t", templates])
    run_command(command)


def replace_imports_in_files(directory: str, package_name: str) -> None:
    from_search_pattern = f"from {package_name}"
    import_search_pattern = f"import {package_name}"
    replace_pattern = f"clients.http.{package_name}"
    path = pathlib.Path(directory)
    for file_path in path.rglob("*.py"):
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        updated_lines = []
        for line in lines:
            line = line.replace(from_search_pattern, f"from {replace_pattern}")
            line = line.replace(import_search_pattern, f"import {replace_pattern}")
            line = line.replace(
                f"klass = getattr({package_name}.models, klass)",
                f"klass = getattr(clients.http.{package_name}.models, klass)"
                )
            updated_lines.append(line)

        with file_path.open("w", encoding="utf-8") as file:
            file.writelines(updated_lines)


def move_files(package_name: str) -> None:
    if os.path.exists(f"clients/http/{package_name}"):
        shutil.rmtree(f"clients/http/{package_name}")

    shutil.move(f"{package_name}/{package_name}", f"clients/http/{package_name}")
    shutil.rmtree(package_name)


def generate(templates: str | None = None) -> None:
    with open('testproject.toml') as config_file:
        config = toml.load(config_file)

    for http_service in config["http"]:
        package_name = http_service["service_name"].replace("-", "_")
        swagger_url = http_service["swagger"]
        generate_api(package_name=package_name, swagger_url=swagger_url, templates=templates)
        move_files(package_name=package_name)
        replace_imports_in_files(directory="clients/http", package_name=package_name)