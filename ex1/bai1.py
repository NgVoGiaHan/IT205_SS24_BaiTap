# 1. Việc gán trực tiếp:
#    order_table1.total_amount = 0
#    đã vi phạm tính Đóng gói (Encapsulation) trong OOP.
#    Thuộc tính total_amount đang là public nên có thể bị sửa đổi từ bên ngoài,
#    làm mất tính toàn vẹn của dữ liệu hóa đơn.

# 2. Để ngăn việc truy cập và gán giá trị trực tiếp từ bên ngoài,
#    cần đổi:
#       total_amount
#    thành:
#       __total_amount
#    Dấu "__" sẽ kích hoạt cơ chế Name Mangling của Python,
#    giúp che giấu thuộc tính khỏi việc truy cập trực tiếp.

# 3. Sau khi che giấu __total_amount,
#    nếu muốn các thành phần khác vẫn đọc được tổng tiền nhưng không được sửa,
#    ta sử dụng decorator @property.

# 4. Trong hàm update_vat_rate():
#       self.vat_rate = new_rate
#    Python không cập nhật Class Attribute vat_rate.
#    Thay vào đó, nó tạo một Instance Attribute mới tên vat_rate
#    cho riêng đối tượng hiện tại (self).
#    Vì vậy chỉ hóa đơn hiện tại thay đổi VAT,
#    còn các hóa đơn khác vẫn dùng VAT cũ.

# 5. Để cập nhật VAT cho toàn bộ hóa đơn trong hệ thống,
#    cần chuyển update_vat_rate thành Class Method bằng @classmethod.
#    Khi đó tham số self sẽ được thay bằng cls.
#
#    Ví dụ:
#    @classmethod
#    def update_vat_rate(cls, new_rate):
#        cls.vat_rate = new_rate
#
#    cls đại diện cho lớp CoffeeOrder,
#    nên mọi đối tượng sẽ cùng sử dụng mức VAT mới.

class CoffeeOrder:
    # Class Attribute
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        return self.__total_amount

    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate

# Tạo hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000)
order_table2.add_item(30000)

print("=== TRƯỚC KHI ĐỔI VAT ===")
print(f"Bàn 1: {order_table1.calculate_final_bill():,.0f} VNĐ")
print(f"Bàn 2: {order_table2.calculate_final_bill():,.0f} VNĐ")

# Thử gian lận
try:
    order_table1.total_amount = 0
except AttributeError as e:
    print("\nKhông thể sửa trực tiếp tổng tiền!")
    print("Lỗi:", e)

# Quản lý cập nhật VAT
CoffeeOrder.update_vat_rate(0.08)

print("\n=== SAU KHI ĐỔI VAT ===")
print(f"VAT Bàn 1: {order_table1.vat_rate:.0%}")
print(f"VAT Bàn 2: {order_table2.vat_rate:.0%}")

print(f"Tổng tiền Bàn 1: {order_table1.calculate_final_bill():,.0f} VNĐ")
print(f"Tổng tiền Bàn 2: {order_table2.calculate_final_bill():,.0f} VNĐ")