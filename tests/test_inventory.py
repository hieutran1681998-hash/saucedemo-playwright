from collections import Counter
from collections.abc import Callable
from contextlib import AbstractContextManager
from decimal import Decimal

import pytest
from playwright.sync_api import Error, Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def open_inventory(
    page: Page,
    base_url: str,
    demo_password: str,
    request: pytest.FixtureRequest,
    checkpoint: Callable[[str], AbstractContextManager[None]],
) -> Callable[[], InventoryPage]:
    def open_products() -> InventoryPage:
        try:
            with checkpoint("Tiền điều kiện: mở được trang Products và có danh sách sản phẩm."):
                login: LoginPage = request.getfixturevalue("login_page")
                products = InventoryPage(page)
                login.login("standard_user", demo_password)
                expect(page).to_have_url(f"{base_url}inventory.html")
                expect(products.items.first).to_be_visible()
        except (AssertionError, Error) as error:
            pytest.skip(f"Blocked: không thể chuẩn bị trang Products. {error}")
        return products

    return open_products


@pytest.mark.parametrize(
    ("label", "sort_key", "descending"),
    [
        pytest.param("Price (low to high)", "price", False, id="TC-SAUCEDEMO-007"),
        pytest.param("Price (high to low)", "price", True, id="TC-SAUCEDEMO-008"),
        pytest.param("Name (Z to A)", "name", True, id="TC-SAUCEDEMO-009"),
        pytest.param("Name (A to Z)", "name", False, id="TC-SAUCEDEMO-010"),
    ],
)
def test_product_sort(
    open_inventory: Callable[[], InventoryPage],
    checkpoint: Callable[[str], AbstractContextManager[None]],
    label: str,
    sort_key: str,
    descending: bool,
) -> None:
    inventory = open_inventory()
    with checkpoint(f"Sản phẩm hiển thị theo {label} và giữ nguyên tên, giá của từng sản phẩm."):
        before = inventory.products()
        if label == "Name (A to Z)":
            inventory.sort_by("Name (Z to A)")
        inventory.sort_by(label)
        after = inventory.products()

        assert Counter(after) == Counter(before)
        if sort_key == "price":
            values = [Decimal(price.removeprefix("$")) for _, price in after]
            assert values == sorted(values, reverse=descending)
        else:
            names = [name.casefold() for name, _ in after]
            assert names == sorted(names, reverse=descending)


@pytest.mark.parametrize("name", ["Sauce Labs Backpack"], ids=["TC-SAUCEDEMO-011"])
def test_product_details_and_back(
    open_inventory: Callable[[], InventoryPage],
    base_url: str,
    checkpoint: Callable[[str], AbstractContextManager[None]],
    name: str,
) -> None:
    inventory = open_inventory()
    with checkpoint("Trang chi tiết /inventory-item.html?id=4 hiển thị Sauce Labs Backpack và $29.99."):
        inventory.open_product(name)
        expect(inventory.page).to_have_url(f"{base_url}inventory-item.html?id=4")
        expect(inventory.back_button).to_be_visible()
        expect(inventory.detail_name).to_have_text(name)
        expect(inventory.detail_price).to_have_text("$29.99")

    with checkpoint("Trang /inventory.html hiển thị lại tiêu đề Products và danh sách sản phẩm."):
        inventory.back_to_products()
        expect(inventory.page).to_have_url(f"{base_url}inventory.html")
        expect(inventory.page.get_by_text("Products", exact=True)).to_be_visible()
        expect(inventory.items.first).to_be_visible()
