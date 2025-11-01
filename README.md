# conghaisonguyen

Ứng dụng web Flask: **Luyện tập phép cộng số nguyên**  
Bao gồm: giao diện tiếng Việt, logo Trường TH & THCS Pháo Đài – Hà Tiên, âm thanh khi đúng/sai, lưu kết quả CSV, bảng điểm cuối buổi.

## Cách dùng nhanh
1. Tải repo này về, hoặc upload toàn bộ file lên GitHub (repo tên `conghaisonguyen`).
2. Vào Render.com, đăng nhập bằng GitHub → **New** → **Web Service** → chọn repository `conghaisonguyen`.
3. Render sẽ tự phát hiện cấu hình từ `render.yaml`. Nhấn **Deploy**.
4. Mở link được Render cung cấp (ví dụ `https://conghaisonguyen.onrender.com`).

## File quan trọng
- `app.py` - mã Flask
- `templates/` - file HTML
- `static/` - CSS, logo, âm thanh
- `requirements.txt` - dependencies
- `render.yaml` - cấu hình deploy cho Render
- `ket_qua.csv` - file kết quả (sẽ được tạo khi có học sinh làm bài)

## Nút "🚀 Triển khai lên Render"
Bạn có thể dùng nút dưới đây để mở nhanh trang tạo Web Service trên Render (sau khi đã push repo lên GitHub):

[🚀 Triển khai lên Render](https://dashboard.render.com/new)

---
Nếu bạn muốn, mình có thể thay thế link bằng script **Deploy to Render** tự động.  
