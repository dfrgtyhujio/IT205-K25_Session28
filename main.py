from tabulate import tabulate

class Order:
    def __init__(self, order_id, customer_name, product_name, cost_price, selling_price, quantity, discount):
        self.order_id = order_id
        self.customer_name = customer_name
        self.product_name = product_name
        self.cost_price = cost_price
        self.selling_price = selling_price
        self.quantity = quantity
        self.discount = discount
        
        self.revenue = 0
        self.profit = 0
        self.profit_type = ""
        
        self.calculate_revenue()
        self.calculate_profit()
        self.classify_profit()

    def calculate_revenue(self):
        self.revenue = self.selling_price * self.quantity - self.discount

    def calculate_profit(self):
        self.profit = (self.selling_price - self.cost_price) * self.quantity - self.discount
        
    def classify_profit(self):
        if self.profit >= 50000000:
            self.profit_type = "Xuất sắc"
        elif self.profit >= 20000000:
            self.profit_type = "Tốt"
        elif self.profit >= 5000000:
            self.profit_type = "Trung bình"
        else:
            self.profit_type = "Kém"

class OrderManager:
    def __init__(self):
       self.orders = []
       

    def display_orders(self, orders_list):
        lst = []
        for i in orders_list:
            cost_price_fmt = f"{i.cost_price:,.0f}"
            selling_price_fmt = f"{i.selling_price:,.0f}"
            revenue_fmt = f"{i.revenue:,.0f}"
            discount_fmt = f"{i.discount:,.0f}"
            profit_fmt = f"{i.profit:,.0f}"

            lst.append([i.order_id, i.customer_name, i.product_name, cost_price_fmt, selling_price_fmt, i.quantity, discount_fmt, revenue_fmt, profit_fmt, i.profit_type])
        print("\n" + tabulate(lst, headers=["Mã đơn hàng", "Tên khách hàng", "Tên sản phẩm", "Giá vốn", "Giá bán", "Số lượng", "Chiết khấu", "Doanh thu", "Lợi nhuận", "Loại lợi nhuận"], tablefmt="github"))
    
    def find_order(self, order_id):
        for order in self.orders:
            if order.order_id == order_id:
                return order
        return None
    
    def input_int(self, prompt, min_value, max_value):
        while True:
            try:
                value = int(input(prompt))
                if value < min_value or value > max_value:
                    print(f"Giá trị nằm trong khoảng {min_value} đến {max_value}")
                    continue
                return value
            except ValueError:
                print("Vui lòng nhập một số nguyên hợp lệ.")
                
    def input_float(self, prompt, min_value):
        while True:
            try:
                value = float(input(prompt))
                if value < min_value:
                    print(f"Giá trị phải lớn hơn hoặc bằng {min_value}")
                    continue
                return value
            except ValueError:
                print("Vui lòng nhập một số thực hợp lệ.")
                
    def input_str(self, prompt):
        while True:
            value = input(prompt).strip()
            if not value:
                print("Giá trị không được để trống!")
                continue
            return value

    def show_all(self):
        print("\n--- DANH SÁCH ĐƠN HÀNG ---")
        if not self.orders:
            print("Danh sách đơn hàng đang rỗng!")
        else:
            self.display_orders(self.orders)
            
    def add_order(self):
        print("\n--- THÊM ĐƠN HÀNG MỚI ---")
        
        while True:
            order_id = input("Nhập mã đơn hàng: ").strip().upper()
            if not order_id:
                print("Mã đơn hàng không được để trống!")
                continue
            if self.find_order(order_id):
                print("Mã đơn hàng đã tồn tại!")
                continue
            break
        
        customer_name = self.input_str("Nhập tên khách hàng: ").strip().title()
        product_name = self.input_str("Nhập tên sản phẩm: ").strip()
        cost_price = self.input_float("Nhập giá vốn: ", 0)
        selling_price = self.input_float("Nhập giá bán: ", cost_price)
        quantity = self.input_int("Nhập số lượng(1-10000): ", 1, 10000)
        discount = self.input_float("Nhập mức chiết khấu: ", 0)
        
        new_order = Order(order_id, customer_name, product_name, cost_price, selling_price, quantity, discount)
        self.orders.append(new_order)
        
        print("\nThêm đơn hàng thành công!")

    def update_order(self):
        print("\n--- CẬP NHẬT ĐƠN HÀNG ---")
        
        update_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()
        order = self.find_order(update_id)
        if not order:
            print("Không tìm thấy đơn hàng cần cập nhật!")
            return
        
        order.cost_price = self.input_float("Nhập giá vốn: ", 0)
        order.selling_price = self.input_float("Nhập giá bán: ", order.cost_price)
        order.quantity = self.input_int("Nhập số lượng(1-10000): ", 1, 10000)
        order.discount = self.input_float("Nhập mức chiết khấu: ", 0)
        
        print("\nCập nhật đơn hàng thành công!")

    def delete_order(self):
        print("\n--- XÓA ĐƠN HÀNG ---")
        
        delete_id = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
        order = self.find_order(delete_id)
        if not order:
            print("Không tìm thấy đơn hàng cần xóa!")
            return
        
        confirm = input(f"Bạn có chắc chắn muốn xóa đơn hàng {order.order_id} không? (y/n): ").strip().lower()
        if confirm == "y":
            self.orders.remove(order)
            print("\nXóa đơn hàng thành công!")
        else:
            print("\nHủy thao tác xóa đơn hàng.")
    
    def search_order(self):
        print("\n--- TÌM KIẾM ĐƠN HÀNG ---")
        
        while True:
            print("\n1. Theo tên khách hàng")
            print("2. Theo tên sản phẩm")
            print("0. Quay lại")
            
            choice = input("Nhập lựa chọn của bạn: ")
            
            if choice == "1":
                keyword = self.input_str("Nhập tên khách hàng cần tìm: ").strip().lower()
                matched_order = []
                for i in self.orders:
                    if keyword in i.customer_name.lower():
                        matched_order.append(i)
                if not matched_order:
                    print("Không tìm thấy đơn hàng phù hợp!")
                else:
                    print("Kết quả tìm kiếm:")
                    self.display_orders(matched_order)
            
            elif choice == "2":
                keyword = self.input_str("Nhập tên sản phẩm cần tìm: ").strip().lower()
                matched_order = []
                for i in self.orders:
                    if keyword in i.product_name.lower():
                        matched_order.append(i)
                if not matched_order:
                    print("Không tìm thấy đơn hàng phù hợp!")
                else:
                    print("Kết quả tìm kiếm:")
                    self.display_orders(matched_order)
                    
            elif choice == "0":
                print("Quay lại menu chính.")
                break
            
            else:
                print("Lựa chọn không hợp lệ!")

    def sort_orders(self):
        print("\n--- SẮP XẾP ĐƠN HÀNG ---")
        
        if not self.orders:
            print("Danh sách đơn hàng đang rỗng!")
            return

        while True:
            print("\n--- SẮP XẾP ĐƠN HÀNG ---")
            print("1. Theo doanh thu tăng dần")
            print("2. Theo doanh thu giảm dần")
            print("3. Theo lợi nhuận tăng dần")
            print("4. Theo lợi nhuận giảm dần")
            print("5. Thoát sắp xếp")

            choice = input("Nhập lựa chọn của bạn: ").strip()

            if choice == "1":
                sorted_orders = sorted(self.orders, key=lambda x: x.revenue)
                print("\nDanh sách đơn hàng theo doanh thu tăng dần:")
                self.display_orders(sorted_orders)

            elif choice == "2":
                sorted_orders = sorted(self.orders, key=lambda x: x.revenue, reverse=True)
                print("\nDanh sách đơn hàng theo doanh thu giảm dần:")
                self.display_orders(sorted_orders)

            elif choice == "3":
                sorted_orders = sorted(self.orders, key=lambda x: x.profit)
                print("\nDanh sách đơn hàng theo lợi nhuận tăng dần:")
                self.display_orders(sorted_orders)

            elif choice == "4":
                sorted_orders = sorted(self.orders, key=lambda x: x.profit, reverse=True)
                print("\nDanh sách đơn hàng theo lợi nhuận giảm dần:")
                self.display_orders(sorted_orders)

            elif choice == "5":
                print("Thoát chức năng sắp xếp.")
                break

            else:
                print("Lựa chọn không hợp lệ!")
    
    def statistics(self):
        print("\n--- THỐNG KÊ LỢI NHUẬN ---")
        
        if not self.orders:
            print("Chưa có dữ liệu để thống kê!")
            return

        total_revenue = sum(i.revenue for i in self.orders)
        print(f"Tổng doanh thu: {total_revenue}")
        total_profit = sum(i.profit for i in self.orders)
        print(f"Tổng lợi nhuận: {total_profit}")

        max_profit = max(i.profit for i in self.orders)
        print(f"Lợi nhuận cao nhất: {max_profit}")
        min_profit = min(i.profit for i in self.orders)
        print(f"Lợi nhuận thấp nhất: {min_profit}")
        
        high = 0
        good = 0
        mid = 0
        low = 0
        
        for i in self.orders:
            if i.profit_type == "Xuất sắc":
                high += 1
            elif i.profit_type == "Tốt":
                good += 1
            elif i.profit_type == "Trung bình":
                mid += 1
            else:
                low += 1
                
        data = [
            ["Xuất sắc", high],
            ["Tốt", good],
            ["Trung bình", mid],
            ["Kém", low]
        ]
        
        print("Bảng phân loại lợi nhuận:")
        print("\n" + tabulate(data, headers=["Loại", "Số lượng"], tablefmt = "simple"))

orders_list = [
    Order("ORD001", "Nguyễn Văn A", "Hệ thống Máy chủ Dell", 35000000, 52000000, 5, 2000000),
    Order("ORD002", "Trần Thị B", "Lô Chuột Logitech", 200000, 350000, 200, 30000),
    Order("ORD003", "Lê Hoàng C", "Bàn phím cơ AKKO sỉ", 800000, 1200000, 20, 40000),
    Order("ORD004", "Phạm Minh D", "Màn hình Samsung Pro", 12000000, 16000000, 1, 800000),
    Order("ORD005", "Vũ Hải E", "Tai nghe Sony High-End", 25000000, 24000000, 2, 1000000)
]


order_manager = OrderManager()
order_manager.orders = orders_list

def show_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Cập nhật đơn hàng")
    print("4. Xóa đơn hàng")
    print("5. Tìm kiếm đơn hàng")
    print("6. Sắp xếp đơn hàng")
    print("7. Thống kê lợi nhuận")
    print("0. Thoát")
    print("=====================================")

def main():
    while True:
        show_menu()
        
        choice = input("Nhập lựa chọn của bạn: ")
        
        if choice == "1":
            order_manager.show_all()
        elif choice == "2":
            order_manager.add_order()
        elif choice == "3":
            order_manager.update_order()
        elif choice == "4":
            order_manager.delete_order()
        elif choice == "5":
            order_manager.search_order()
        elif choice == "6":
            order_manager.sort_orders()
        elif choice == "7":
            order_manager.statistics()
        elif choice == "0":
            print("Cảm ơn bạn đã sử dụng dịch vụ!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")

if __name__ == "__main__":
    main()