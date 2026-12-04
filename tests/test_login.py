from collections.abc import Callable
from contextlib import AbstractContextManager

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


@pytest.mark.parametrize("username", ["standard_user"], ids=["TC-SAUCEDEMO-001"])
def test_login_opens_products(
    login_page: LoginPage,
    base_url: str,
    demo_password: str,
    username: str,
    checkpoint: Callable[[str], AbstractContextManager[None]],
) -> None:
    with checkpoint("URL là /inventory.html, hiển thị tiêu đề Products và danh sách sản phẩm."):
        login_page.login(username, demo_password)
        expect(login_page.page).to_have_url(f"{base_url}inventory.html")
        expect(login_page.page.get_by_text("Products", exact=True)).to_be_visible()
        expect(login_page.page.get_by_test_id("inventory-list")).to_be_visible()
        expect(login_page.page.get_by_test_id("inventory-item").first).to_be_visible()


@pytest.mark.parametrize(
    ("username", "password_override", "error_message"),
    [
        pytest.param(
            "standard_user",
            "wrong_password",
            "Username and password do not match any user in this service",
            id="TC-SAUCEDEMO-002",
        ),
        pytest.param(
            "locked_out_user", None, "Sorry, this user has been locked out.",
            id="TC-SAUCEDEMO-003",
        ),
        pytest.param("", None, "Username is required", id="TC-SAUCEDEMO-004"),
        pytest.param("standard_user", "", "Password is required", id="TC-SAUCEDEMO-005"),
        pytest.param("", "", "Username is required", id="TC-SAUCEDEMO-006"),
    ],
)
def test_login_shows_error(
    login_page: LoginPage,
    base_url: str,
    demo_password: str,
    username: str,
    password_override: str | None,
    error_message: str,
    checkpoint: Callable[[str], AbstractContextManager[None]],
) -> None:
    password = demo_password if password_override is None else password_override
    expected_error = f"Epic sadface: {error_message}"
    with checkpoint(f"Trang Login vẫn hiển thị và có thông báo “{expected_error}”."):
        login_page.login(username, password)
        expect(login_page.page).to_have_url(base_url)
        expect(login_page.login_button).to_be_visible()
        expect(login_page.error).to_be_visible()
        expect(login_page.error).to_have_text(expected_error)
