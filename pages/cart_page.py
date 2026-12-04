from playwright.sync_api import Locator, Page


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.cart_link = page.get_by_test_id("shopping-cart-link")
        self.badge = page.get_by_test_id("shopping-cart-badge")
        self.title = page.get_by_test_id("title")
        self.items = page.get_by_test_id("cart-list").get_by_test_id("inventory-item")
        self.continue_button = page.get_by_role("button", name="Continue Shopping")
        self.checkout_button = page.get_by_role("button", name="Checkout", exact=True)

    def item(self, name: str) -> Locator:
        return self.items.filter(has=self.page.get_by_text(name, exact=True))

    def open(self) -> None:
        self.cart_link.click()

    def remove(self, name: str) -> None:
        self.item(name).get_by_role("button", name="Remove", exact=True).click()

    def continue_shopping(self) -> None:
        self.continue_button.click()

    def checkout(self) -> None:
        self.checkout_button.click()
