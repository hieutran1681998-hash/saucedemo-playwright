# Test case Inventory SauceDemo

- Nguồn khảo sát là [Products trên SauceDemo](https://www.saucedemo.com/inventory.html), chạy trên Chromium desktop.
- Mỗi case dùng BrowserContext mới và đăng nhập bằng tài khoản demo `standard_user`. Các case sắp xếp ghi nhận cặp tên và giá của mỗi sản phẩm trước khi thao tác.
- Kiểm thử các lựa chọn sắp xếp và luồng điều hướng chi tiết. Dữ liệu khảo sát gồm 6 sản phẩm, trong đó hai sản phẩm đồng giá `$15.99`.
- `TC-SAUCEDEMO-007` đến `010` có ưu tiên P1. `TC-SAUCEDEMO-011` có ưu tiên P0. Việc hiển thị danh sách sau đăng nhập đã được bao phủ bởi `TC-SAUCEDEMO-001`.

| ID | Tên TC | Các bước thực hiện | Kết quả mong muốn |
|---|---|---|---|
| TC-SAUCEDEMO-007 | Sắp xếp giá tăng dần | 1. Chọn `Price (low to high)`. | - Giá hiển thị từ thấp đến cao, cho phép các mức giá bằng nhau.<br>- Danh sách giữ đủ sản phẩm và giá tương ứng. |
| TC-SAUCEDEMO-008 | Sắp xếp giá giảm dần | 1. Chọn `Price (high to low)`. | - Giá hiển thị từ cao đến thấp, cho phép các mức giá bằng nhau.<br>- Danh sách giữ đủ sản phẩm và giá tương ứng. |
| TC-SAUCEDEMO-009 | Sắp xếp tên từ Z đến A | 1. Chọn `Name (Z to A)`. | - Tên sản phẩm hiển thị theo thứ tự Z đến A.<br>- Danh sách giữ đủ sản phẩm và giá tương ứng. |
| TC-SAUCEDEMO-010 | Sắp xếp lại tên từ A đến Z | 1. Chọn `Name (Z to A)`.<br>2. Chọn `Name (A to Z)`. | - Tên sản phẩm hiển thị theo thứ tự A đến Z.<br>- Danh sách giữ đủ sản phẩm và giá tương ứng. |
| TC-SAUCEDEMO-011 | Mở chi tiết và quay lại Products | 1. Chọn tên `Sauce Labs Backpack`.<br>2. Bấm `Back to products`. | - Trang chi tiết có URL `/inventory-item.html?id=4` và hiển thị `Sauce Labs Backpack` với giá `$29.99`.<br>- Trang `Products` có URL `/inventory.html` và hiển thị lại danh sách sản phẩm. |
