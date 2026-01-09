import json
from contextlib import contextmanager
from typing import (
    Generator,
)

import requests
from dm_api_account.dm_api_account.exceptions import ApiException


@contextmanager
def check_status_code_http(
    exception: type[ApiException],
    expected_status_code: requests.codes = requests.codes.OK,
    expected_title: str | None = "",
    expected_errors: dict | None = None,
) -> Generator:
    exp_errors = expected_errors or {}
    try:
        yield

        if expected_status_code != requests.codes.OK:
            raise AssertionError(f"Ожидаемый статус код должен быть равен {expected_status_code}")

        if expected_title:
            raise AssertionError(f'Должно быть получено сообщение "{expected_title}", но запрос прошел успешно')

        if expected_errors:
            raise AssertionError(f'Должны быть получены ошибки "{exp_errors}", но запрос прошел успешно')
    except exception as e:
        actual_json = json.loads(e.body or "")
        actual_status_code = e.status
        actual_title = actual_json.get("title", "")
        actual_errors = actual_json.get("errors", {})

        assert actual_status_code == expected_status_code, (
            f"Ожидался статус код {expected_status_code}, а получил {actual_status_code}"
        )
        assert actual_title == expected_title, f'Ожидалось сообщение "{expected_title}", а получили "{actual_title}"'
        if expected_errors:
            assert actual_errors == expected_errors, (
                f'Ожидалась ошибка "{expected_errors}", а получили "{actual_errors}"'
            )
