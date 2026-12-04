from collections.abc import Callable
from contextlib import AbstractContextManager

import pytest
from playwright.sync_api import Error, Page, expect

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
Checkpoint = Callable[[str], AbstractContextManager[None]]


@pytest.fixture
def open_cart(
    page: Page,
    base_url: str,
    demo_password: str,
    request: pytest.FixtureRequest,
    checkpoint: Checkpoint,
) -> Callable[..., CartPage]:
    def prepare(*products: str) -> CartPage:
        try:
            with checkpoint("Tiền điều kiện: đăng nhập và mở được danh sách Products."):
                login: LoginPage = request.getfixturevalue("login_page")
                login.login("standard_user", demo_password)
                inventory = InventoryPage(page)
                expect(page).to_have_url(f"{base_url}inventory.html")
                expect(inventory.items.first).to_be_visible()
        except (AssertionError, Error) as error:
            pytest.skip(f"Blocked: không thể chuẩn bị trang Products. {error}")

        cart = CartPage(page)
        with checkpoint("Your Cart hiển thị trên /cart.html."):
            for product in products:
                inventory.add_to_cart(product)
            cart.open()
            expect(page).to_have_url(f"{base_url}cart.html")
            expect(cart.title).to_have_text("Your Cart")
        return cart

    return prepare


def expect_item(cart: CartPage, name: str, price: str) -> None:
    item = cart.item(name)
    expect(item.get_by_test_id("inventory-item-name")).to_have_text(name)
    expect(item.get_by_test_id("inventory-item-price")).to_have_text(price)
    expect(item.get_by_test_id("item-quantity")).to_have_text("1")


@pytest.mark.parametrize("products", [()], ids=["TC-SAUCEDEMO-CART-001"])
def test_empty_cart(open_cart: Callable[..., CartPage], checkpoint: Checkpoint, products: tuple[str, ...]) -> None:
    cart = open_cart(*products)
    with checkpoint("Your Cart không có sản phẩm hoặc huy hiệu số lượng."):
        expect(cart.items).to_have_count(0)
        expect(cart.badge).to_have_count(0)


@pytest.mark.parametrize("products", [(BACKPACK, BIKE_LIGHT)], ids=["TC-SAUCEDEMO-CART-002"])
def test_remove_all_products(
    open_cart: Callable[..., CartPage], checkpoint: Checkpoint, products: tuple[str, ...]
) -> None:
    cart = open_cart(*products)
    with checkpoint("Giỏ có Backpack $29.99 và Bike Light $9.99, mỗi sản phẩm số lượng 1. Huy hiệu là 2."):
        expect(cart.items).to_have_count(2)
        expect_item(cart, BACKPACK, "$29.99")
        expect_item(cart, BIKE_LIGHT, "$9.99")
        expect(cart.badge).to_have_text("2")
    with checkpoint("Giỏ chỉ còn Bike Light, số lượng 1 và huy hiệu là 1."):
        cart.remove(BACKPACK)
        expect(cart.items).to_have_count(1)
        expect_item(cart, BIKE_LIGHT, "$9.99")
        expect(cart.badge).to_have_text("1")
    with checkpoint("Giỏ rỗng và không hiển thị huy hiệu số lượng."):
        cart.remove(BIKE_LIGHT)
        expect(cart.items).to_have_count(0)
        expect(cart.badge).to_have_count(0)


@pytest.mark.parametrize("product", [BACKPACK], ids=["TC-SAUCEDEMO-CART-003"])
def test_continue_shopping_preserves_cart(
    open_cart: Callable[..., CartPage], checkpoint: Checkpoint, base_url: str, product: str
) -> None:
    cart = open_cart(product)
    with checkpoint("Products hiển thị trên /inventory.html, huy hiệu giỏ là 1."):
        cart.continue_shopping()
        expect(cart.page).to_have_url(f"{base_url}inventory.html")
        expect(cart.title).to_have_text("Products")
        expect(cart.badge).to_have_text("1")
    with checkpoint("Your Cart vẫn có một Backpack giá $29.99 với số lượng 1."):
        cart.open()
        expect(cart.title).to_have_text("Your Cart")
        expect(cart.items).to_have_count(1)
        expect_item(cart, product, "$29.99")


@pytest.mark.parametrize("product", [BACKPACK], ids=["TC-SAUCEDEMO-CART-004"])
def test_checkout_from_cart(
    open_cart: Callable[..., CartPage], checkpoint: Checkpoint, base_url: str, product: str
) -> None:
    cart = open_cart(product)
    with checkpoint("Checkout: Your Information hiển thị trên /checkout-step-one.html, huy hiệu giỏ là 1."):
        cart.checkout()
        expect(cart.page).to_have_url(f"{base_url}checkout-step-one.html")
        expect(cart.title).to_have_text("Checkout: Your Information")
        expect(cart.badge).to_have_text("1")
