from project_gen.utils.download import download
from project_gen.utils.generate import (
    generate_api,
    move_files,
    replace_imports_in_files,
)

PACKAGE_NAME = "common_service"
#download()
generate_api(
    package_name=PACKAGE_NAME,
    swagger_url="http://185.185.143.231:5051/swagger/Common/swagger.json",
)
move_files(package_name=PACKAGE_NAME)
replace_imports_in_files(directory="clients/http", package_name=PACKAGE_NAME)
