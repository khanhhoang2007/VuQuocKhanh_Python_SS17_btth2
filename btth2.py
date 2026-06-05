product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
]

while True:
    choice = input("""
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
Chọn chức năng (1-4):  """)
    match choice:
        case "1":
            # Chức năng 1: Hiển thị tem nhãn. Hệ thống gọi một hàm duyệt qua product_list.
            # Sử dụng split('-') để tách chuỗi thành các thuộc tính.
            # Tạo một biến chứa template chuỗi, sử dụng str.format_map() kết hợp
            # với từ điển (tạo nhanh từ các thuộc tính vừa tách) để in ra tem nhãn.
            # Yêu cầu Format Số: Giá tiền phải dùng F-String định dạng có
            # dấu phẩy phân cách hàng nghìn (:,). Mã sản phẩm phải được căn lề trái (padding) 10 ký tự.
            for product in product_list:
                code, name, price, rating = product.split("-")
                template = "Mã: {code:<10} | Tên: {name} | Giá: {price:,} VND | Đánh giá: {rating} sao"
                print(
                    template.format_map(
                        {
                            "code": code,
                            "name": name,
                            "price": int(price),
                            "rating": rating,
                        }
                    )
                )
        case "2":
            # Chức năng 2: Sắp xếp thông minh (list.sort với key) Hệ thống gọi hàm sắp xếp lại product_list.
            # Sử dụng list.sort(key=...). Bên trong key, viết một hàm (hoặc lambda) để tách chuỗi
            # và lấy ra Rating (kiểu float) và Giá (kiểu int).
            # Yêu cầu sắp xếp: Ưu tiên Đánh giá (Rating) từ cao xuống thấp. Nếu Đánh giá
            # bằng nhau, tiếp tục sắp xếp theo Giá tiền từ thấp đến cao.
            product_list.sort(
                key=lambda p: (
                    -float(p.split("-")[3]),  # Sắp xếp theo Rating giảm dần
                    int(
                        p.split("-")[2]
                    ),  # Nếu Rating bằng nhau, sắp xếp theo Giá tăng dần
                )
            )
            print("Sản phẩm đã được sắp xếp thông minh!")
        case "3":
            # Chức năng 3: Tính tổng giá trị (functools.reduce) Hệ thống gọi hàm tính toán:
            # Đầu tiên, dùng List Comprehension hoặc map/split để trích xuất
            # ra một danh sách (List) chỉ chứa các con số Giá tiền (kiểu int).
            # Gọi functools.reduce() để cộng dồn tất cả các giá tiền trong danh sách này lại.
            # Return giá trị tổng và in ra màn hình với F-String định dạng số.
            from functools import reduce

            total_value = reduce(
                lambda x, y: x + y, [int(p.split("-")[2]) for p in product_list]
            )
            print(f"Tổng giá trị kho hàng: {total_value:,} VND")
        case "4":
            print("Kết thúc!")
            break
        case _:
            print("Dữ liệu không hợp lệ")
