import logging

from playwright.sync_api import Page


logger = logging.getLogger(__name__)


class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login", exact=True)
        self.error = page.get_by_test_id("error")

    def open(self, url: str) -> None:
        logger.info("Đang mở trang Login.")
        self.page.goto(url, wait_until="domcontentloaded")
        logger.info("Đã mở trang Login.")

    def login(self, username: str, password: str) -> None:
        self.username.fill(username)
        self.password.fill(password)
        logger.info(
            "Đã chuẩn bị form Login (Username %s, Password %s).",
            "có dữ liệu" if username else "để trống",
            "có dữ liệu" if password else "để trống",
        )
        self.login_button.click()
        logger.info("Đã bấm Login.")
