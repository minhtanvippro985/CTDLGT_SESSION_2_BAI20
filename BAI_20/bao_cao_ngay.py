"""Báo cáo cuối ngày của sàn Shopee. Hàm daily_report là bản đang chạy; bạn viết daily_report_fast."""


def daily_report(orders):
    """Có sẵn: bản đang chạy. orders là list dict {"code", "buyer", "amount"}. Không sửa hàm này."""
    total = 0
    for o in orders:
        total += o["amount"]

    buyers = []
    for o in orders:
        if o["buyer"] not in buyers:
            buyers.append(o["buyer"])

    best_buyer, best_spent = None, -1
    for b in buyers:
        spent = 0
        for o in orders:
            if o["buyer"] == b:
                spent += o["amount"]
        if spent > best_spent:
            best_buyer, best_spent = b, spent

    big = []
    for o in orders:
        average = sum(x["amount"] for x in orders) / len(orders)
        if o["amount"] > 2 * average:
            big.append(o["code"])

    orders.sort(key=lambda o: o["amount"], reverse=True)
    return {"total": total, "buyers": len(buyers), "best_buyer": best_buyer,
            "big_orders": big, "largest": orders[0]["code"]}


def _summarize_buyers(orders):
    """Gom đơn theo khách bằng sắp xếp bộ (buyer, idx, amount) -> O(n log n) thời gian, O(n) bộ nhớ phụ."""
    # Lưu idx để biết khách nào xuất hiện trước trong danh sách gốc khi tổng chi bằng nhau
    records = [(o["buyer"], idx, o["amount"]) for idx, o in enumerate(orders)]
    records.sort(key=lambda item: (item[0], item[1]))

    buyers_count = 0
    best_buyer = None
    best_spent = -1
    best_first_idx = len(orders)

    n = len(records)
    i = 0
    while i < n:
        cur_buyer = records[i][0]
        first_idx = records[i][1]
        spent = 0

        while i < n and records[i][0] == cur_buyer:
            spent += records[i][2]
            i += 1

        buyers_count += 1
        if spent > best_spent or (spent == best_spent and first_idx < best_first_idx):
            best_buyer = cur_buyer
            best_spent = spent
            best_first_idx = first_idx

    return buyers_count, best_buyer


def daily_report_fast(orders):
    """Bản bạn viết: cùng kết quả với daily_report, chạy 200.000 đơn trong 3 giây, không sửa orders (xem đề, mục 2)."""
    if not orders:
        return {
            "total": 0,
            "buyers": 0,
            "best_buyer": None,
            "big_orders": [],
            "largest": None,
        }

    # Duyệt 1 lần để tính tổng doanh thu và đơn có giá trị cao nhất (giữ đơn đứng trước nếu bằng nhau)
    total = 0
    largest_code = None
    max_amount = None
    for o in orders:
        amt = o["amount"]
        total += amt
        if max_amount is None or amt > max_amount:
            max_amount = amt
            largest_code = o["code"]

    average = total / len(orders)
    threshold = 2 * average

    # Duyệt 1 lần giữ nguyên thứ tự gốc cho big_orders mà không sửa list orders
    big = [o["code"] for o in orders if o["amount"] > threshold]

    buyers_count, best_buyer = _summarize_buyers(orders)

    return {
        "total": total,
        "buyers": buyers_count,
        "best_buyer": best_buyer,
        "big_orders": big,
        "largest": largest_code,
    }


if __name__ == "__main__":
    def sample():
        return [
            {"code": "DH01", "buyer": "an", "amount": 300000},
            {"code": "DH02", "buyer": "binh", "amount": 1500000},
            {"code": "DH03", "buyer": "an", "amount": 200000},
            {"code": "DH04", "buyer": "chi", "amount": 250000},
            {"code": "DH05", "buyer": "binh", "amount": 100000},
            {"code": "DH06", "buyer": "dung", "amount": 1600000},
            {"code": "DH07", "buyer": "an", "amount": 150000},
        ]
    orders = sample()
    print("Bản đang chạy:", daily_report(orders))
    print("Thứ tự đơn sau khi chạy:", [o["code"] for o in orders])
    orders = sample()
    print("Bản của bạn:  ", daily_report_fast(orders))
    print("Thứ tự đơn sau khi chạy:", [o["code"] for o in orders])
    print("Ngày chưa có đơn:", daily_report_fast([]))