import base64
import logging
import os
from collections.abc import Callable, Iterator
from contextlib import AbstractContextManager, contextmanager
from html import escape

import pytest
from playwright.sync_api import Error, Page, Playwright
from pytest_html import extras as html_extras

from pages.login_page import LoginPage


logger = logging.getLogger(__name__)


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("SAUCEDEMO_BASE_URL", "https://www.saucedemo.com").rstrip("/") + "/"


@pytest.fixture(scope="session")
def demo_password() -> str:
    return os.getenv("SAUCEDEMO_PASSWORD", "secret_sauce")


@pytest.fixture
def login_page(page: Page, playwright: Playwright, base_url: str) -> LoginPage:
    playwright.selectors.set_test_id_attribute("data-test")
    login = LoginPage(page)
    login.open(base_url)
    return login


@pytest.fixture
def checkpoint(
    page: Page, extras: list[dict]
) -> Callable[[str], AbstractContextManager[None]]:
    @contextmanager
    def record(expected: str) -> Iterator[None]:
        logger.info("Kỳ vọng: %s", expected)
        try:
            yield
            logger.info("Đạt: %s", expected)
        finally:
            try:
                screenshot = page.screenshot(timeout=5000)
                encoded = base64.b64encode(screenshot).decode("ascii")
                evidence = (
                    f'<img src="data:image/png;base64,{encoded}" '
                    'alt="Ảnh trạng thái UI thực tế" style="max-width:100%;height:auto">'
                )
            except Error:
                logger.warning("Không chụp được ảnh trạng thái tại điểm kiểm tra.")
                evidence = "<p>Không chụp được ảnh trạng thái tại điểm kiểm tra.</p>"
            extras.append(
                html_extras.html(f"<p><strong>Kỳ vọng:</strong> {escape(expected)}</p>{evidence}")
            )

    return record
