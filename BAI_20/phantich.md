Đầu vào: orders là list các dict có khóa "code" (str), "buyer" (str), "amount" (int/float)


edge case 1 : So sánh spent > best_spent hoặc (spent == best_spent và first_idx < best_first_idx)\

edge case 2 : Chỉ cập nhật khi amt > max_amount -> chọn đơn đứng trước

edge case 3 : Không gọi .sort() trên orders; giữ nguyên thứ tự gốc

edge case 4 : Ngày không có đơn []

edge case 5 : sắp xếp mảng bộ (buyer, idx, amount) thay cho quét lồng nhau