# Test case Login SauceDemo

- Phạm vi gồm 6 test case chức năng trên Chromium desktop, mỗi case dùng BrowserContext mới.
- Nguồn đối chiếu gồm [SauceDemo](https://www.saucedemo.com/) và [tài liệu đào tạo Sauce Labs](https://saucelabs-training.github.io/slides.pdf#page=27). Phiên bản triển khai và thông báo lỗi chưa được xác minh trực tiếp.
- Tiền điều kiện chung là trình duyệt chưa đăng nhập. Tài khoản demo gồm `standard_user` và `locked_out_user`, cùng mật khẩu `secret_sauce`.
- Phương pháp gồm phân vùng tương đương cho thông tin đăng nhập và tổ hợp điều kiện cho các trường bắt buộc.
- TC-SAUCEDEMO-001 có ưu tiên P0. TC-SAUCEDEMO-002 đến TC-SAUCEDEMO-006 có ưu tiên P1. Cả 6 case cần viết script mới.

| ID | Tên TC | Các bước thực hiện | Kết quả mong muốn |
|---|---|---|---|
| TC-SAUCEDEMO-001 | Đăng nhập thành công | 1. Mở trang Login.<br>2. Nhập `standard_user` và `secret_sauce`.<br>3. Bấm `Login`. | - URL là `/inventory.html`.<br>- Tiêu đề `Products` và danh sách sản phẩm được hiển thị. |
| TC-SAUCEDEMO-002 | Từ chối mật khẩu sai | 1. Mở trang Login.<br>2. Nhập `standard_user` và `wrong_password`.<br>3. Bấm `Login`. | - Trang Login vẫn hiển thị.<br>- Hiển thị thông báo thông tin đăng nhập không khớp. |
| TC-SAUCEDEMO-003 | Từ chối tài khoản bị khóa | 1. Mở trang Login.<br>2. Nhập `locked_out_user` và `secret_sauce`.<br>3. Bấm `Login`. | - Trang Login vẫn hiển thị.<br>- Hiển thị thông báo tài khoản bị khóa. |
| TC-SAUCEDEMO-004 | Bỏ trống Username | 1. Mở trang Login.<br>2. Để trống `Username` và nhập `secret_sauce` vào `Password`.<br>3. Bấm `Login`. | - Trang Login vẫn hiển thị.<br>- Hiển thị `Epic sadface: Username is required`. |
| TC-SAUCEDEMO-005 | Bỏ trống Password | 1. Mở trang Login.<br>2. Nhập `standard_user` và để trống `Password`.<br>3. Bấm `Login`. | - Trang Login vẫn hiển thị.<br>- Hiển thị `Epic sadface: Password is required`. |
| TC-SAUCEDEMO-006 | Bỏ trống cả hai trường | 1. Mở trang Login.<br>2. Để trống `Username` và `Password`.<br>3. Bấm `Login`. | - Trang Login vẫn hiển thị.<br>- Hiển thị `Epic sadface: Username is required`. |
