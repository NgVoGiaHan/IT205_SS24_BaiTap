# 1. Nếu thuộc tính points để ở dạng public,
#    người dùng có thể gán các giá trị không hợp lệ như:
#       card.points = -50
#       card.points = "một trăm"
#
#    Điều này làm mất tính toàn vẹn dữ liệu (Data Integrity),
#    khiến các phép cộng/trừ điểm hoặc các chức năng tính thưởng,
#    xếp hạng thành viên có thể cho ra kết quả sai hoặc gây lỗi chương trình.

# 2. Sau khi đổi points thành __points để đóng gói dữ liệu,
#    cần sử dụng @property kết hợp với @points.setter.
#
#    @property:
#       Cho phép đọc dữ liệu.
#
#    @points.setter:
#       Tạo bộ lọc kiểm tra dữ liệu trước khi gán giá trị mới.
#
#    Ví dụ:
#       - Phải là kiểu int
#       - Giá trị phải >= 0
#
#    Nếu không hợp lệ thì từ chối cập nhật.

# 3. Hàm is_eligible_for_voucher chỉ nhận bill_amount
#    và kiểm tra:
#       bill_amount >= 200000
#
#    Hàm này không sử dụng bất kỳ thuộc tính nào của object:
#       self.customer_name
#       self.points
#
#    Vì vậy tham số self là dư thừa.
#    Việc định nghĩa thành Instance Method là thiết kế chưa hợp lý,
#    vì muốn sử dụng phải tạo object mặc dù không cần dữ liệu của object đó.

# 4. Để gọi trực tiếp:
#       MemberCard.is_eligible_for_voucher(250000)
#
#    ta sử dụng @staticmethod.
#
#    @staticmethod:
#       - Không nhận self.
#       - Không nhận cls.
#       - Hoạt động như một hàm tiện ích nằm bên trong class.
#
#    Khác với @classmethod:
#       - @classmethod nhận tham số cls.
#       - Có thể truy cập và thay đổi Class Attribute.
#
#    Trong khi @staticmethod hoàn toàn độc lập với object và class.

class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Số điểm cộng thêm không hợp lệ!")

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

# Kiểm thử 
card1 = MemberCard("Le Van C", 100)

print("Điểm ban đầu:", card1.points)

# Thử gán giá trị âm
card1.points = -50

# Thử gán chuỗi
card1.points = "một trăm"

print("Điểm sau khi nhập sai:", card1.points)

# Kiểm tra voucher trực tiếp từ Class
result = MemberCard.is_eligible_for_voucher(250000)

print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")