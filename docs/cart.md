# Test case Cart SauceDemo

- Nguồn khảo sát là [Your Cart trên SauceDemo](https://www.saucedemo.com/cart.html), chạy trên Chromium desktop với tài khoản demo `standard_user` và BrowserContext mới cho từng case.
- Danh mục test gồm `Sauce Labs Backpack` ($29.99) và `Sauce Labs Bike Light` ($9.99). Case `003` và `004` bắt đầu với một `Sauce Labs Backpack` trong giỏ.
- Dùng kiểm thử chuyển trạng thái cho giỏ rỗng, giỏ có hàng và xóa hàng. Các case `002`, `004` có ưu tiên P0. Các case `001`, `003` có ưu tiên P1. Cả bốn case được tự động hóa trong `tests/test_cart.py`.

| ID | Tên TC | Các bước thực hiện | Kết quả mong muốn |
|---|---|---|---|
| TC-SAUCEDEMO-CART-001 | Hiển thị giỏ rỗng | 1. Mở giỏ hàng từ `Products`. | - URL là `/cart.html` và hiển thị `Your Cart`.<br>- Giỏ không có dòng sản phẩm và biểu tượng giỏ không có huy hiệu số lượng. |
| TC-SAUCEDEMO-CART-002 | Thêm hai sản phẩm rồi xóa hết | 1. Thêm Backpack và Bike Light từ `Products`.<br>2. Mở giỏ hàng.<br>3. Bấm `Remove` trên dòng Backpack.<br>4. Bấm `Remove` trên dòng Bike Light. | - Giỏ hiển thị hai sản phẩm đúng tên, đúng giá, mỗi dòng có số lượng `1` và huy hiệu là `2`.<br>- Khi chỉ còn Bike Light, giỏ hiển thị đúng sản phẩm đó và huy hiệu là `1`.<br>- Giỏ rỗng và huy hiệu biến mất khi không còn sản phẩm. |
| TC-SAUCEDEMO-CART-003 | Quay về Products và giữ giỏ | 1. Mở giỏ hàng.<br>2. Bấm `Continue Shopping`.<br>3. Mở lại giỏ hàng. | - Trang `Products` có URL `/inventory.html` và huy hiệu giỏ là `1`.<br>- Giỏ hiển thị đúng một Backpack với số lượng `1` và giá `$29.99`. |
| TC-SAUCEDEMO-CART-004 | Mở Checkout từ giỏ có hàng | 1. Mở giỏ hàng.<br>2. Bấm `Checkout`. | - URL là `/checkout-step-one.html` và hiển thị `Checkout: Your Information`.<br>- Huy hiệu giỏ vẫn là `1`. |
