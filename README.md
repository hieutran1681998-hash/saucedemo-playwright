# SauceDemo Login UI tests

Bộ kiểm thử tự động cho màn hình Login của [SauceDemo](https://www.saucedemo.com/) dùng Python 3.10, Playwright, Chromium và pytest. Xem [6 test case](docs/login.md) để đối chiếu dữ liệu và kết quả mong muốn.

## Chạy trên Windows PowerShell

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe -m playwright install chromium --only-shell
.venv/Scripts/python.exe -m pytest tests/test_login.py --html=reports/login.html --self-contained-html
```

Mở `reports/login.html` trong trình duyệt rồi chọn **Show all details** để xem kỳ vọng và ảnh UI theo từng case. Để chạy toàn bộ suite, bỏ đối số `tests/test_login.py` khỏi lệnh pytest.

## Chạy trên GitHub Actions

Workflow **Login UI tests** chạy khi push vào `main`, khi có pull request vào `main`, hoặc khi chọn **Run workflow** trong tab **Actions**. Mở lượt chạy và tải artifact **login-test-results**. Giải nén rồi mở `reports/login.html` trong trình duyệt. Workflow vẫn tải báo cáo đã tạo nếu pytest trả về lỗi.
