# =====================================
# HỆ THỐNG SÀNG LỌC TIỀN PHẪU THUẬT
# =====================================

try:
    # Nhập dữ liệu
    age = int(input("Nhập tuổi bệnh nhân: "))
    blood_pressure = int(input("Nhập huyết áp tâm thu: "))
    blood_sugar = int(input("Nhập đường huyết: "))

    # =========================
    # KIỂM TRA DỮ LIỆU ÂM
    # =========================
    if age < 0 or blood_pressure < 0 or blood_sugar < 0:
        print("Dữ liệu nhập vào không hợp lệ")

    else:
        # =========================
        # XÉT ĐIỀU KIỆN PHẪU THUẬT
        # =========================

        if age >= 75:
            print("TỪ CHỐI PHẪU THUẬT")
            print("Lý do: Tuổi bệnh nhân vượt mức cho phép")

        elif blood_pressure < 90 or blood_pressure > 140:
            print("TỪ CHỐI PHẪU THUẬT")
            print("Lý do: Huyết áp không nằm trong ngưỡng an toàn")

        elif blood_sugar >= 150:
            print("TỪ CHỐI PHẪU THUẬT")
            print("Lý do: Đường huyết quá cao")

        else:
            print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")

except ValueError:
    print("Dữ liệu nhập vào không hợp lệ")