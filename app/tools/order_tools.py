from langchain.tools import tool

# Mô phỏng database đơn hàng
MOCK_DB = {
    "ORD123": {"status": "Đang giao hàng", "expected_date": "2024-06-30"},
    "ORD456": {"status": "Đã hủy", "expected_date": "N/A"}
}

@tool
def get_order_status(order_id: str) -> str:
    """
    Sử dụng công cụ này để kiểm tra trạng thái đơn hàng của khách hàng.
    Input phải là mã đơn hàng (ví dụ: ORD123).
    """
    order = MOCK_DB.get(order_id.upper())
    if order:
        return f"Đơn hàng {order_id} hiện tại: {order['status']}. Ngày giao dự kiến: {order['expected_date']}."
    return f"Không tìm thấy đơn hàng nào với mã {order_id}. Vui lòng kiểm tra lại."