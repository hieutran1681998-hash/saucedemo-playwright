# SauceDemo UI tests

Bộ kiểm thử tự động cho [SauceDemo](https://www.saucedemo.com/) dùng Python 3.10, Playwright, Chromium và pytest. Xem [6 test case Login](docs/login.md), [5 test case Inventory](docs/inventory.md) và [4 test case Cart](docs/cart.md).

## Chạy trên Windows PowerShell

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe -m playwright install chromium --only-shell
.venv/Scripts/python.exe -m pytest tests/test_login.py --html=reports/login.html --self-contained-html
.venv/Scripts/python.exe -m pytest tests/test_inventory.py --html=reports/inventory.html --self-contained-html
.venv/Scripts/python.exe -m pytest tests/test_cart.py --html=reports/cart.html --self-contained-html
.venv/Scripts/python.exe -m pytest --html=reports/regression.html --self-contained-html
```

Mở báo cáo HTML tương ứng trong trình duyệt rồi chọn **Show all details** để xem kỳ vọng và ảnh UI theo từng case.

## Chạy trên GitHub Actions

Workflow **SauceDemo UI tests** chạy khi push vào `main`, khi có pull request vào `main`, hoặc khi chọn **Run workflow** trong tab **Actions**. Các nhóm chạy độc lập và tải báo cáo đã tạo lên các artifact `login-test-results`, `inventory-test-results` và `cart-test-results`, kể cả khi pytest trả về lỗi. Giải nén artifact rồi mở file HTML tương ứng trong trình duyệt.
