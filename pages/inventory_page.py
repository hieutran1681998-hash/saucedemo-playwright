from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.sort = page.get_by_test_id("product-sort-container")
        self.items = page.get_by_test_id("inventory-list").get_by_test_id("inventory-item")
        self.detail_name = page.get_by_test_id("inventory-item-name").filter(visible=True)
        self.detail_price = page.get_by_test_id("inventory-item-price").filter(visible=True)
        self.back_button = page.get_by_role("button", name="Back to products")

    def products(self) -> list[tuple[str, str]]:
        return [
            (
                item.get_by_test_id("inventory-item-name").inner_text(),
                item.get_by_test_id("inventory-item-price").inner_text(),
            )
            for item in self.items.all()
        ]

    def sort_by(self, label: str) -> None:
        self.sort.select_option(label=label)

    def open_product(self, name: str) -> None:
        self.items.get_by_text(name, exact=True).click()

    def add_to_cart(self, name: str) -> None:
        item = self.items.filter(has=self.page.get_by_text(name, exact=True))
        item.get_by_role("button", name="Add to cart", exact=True).click()

    def back_to_products(self) -> None:
        self.back_button.click()
