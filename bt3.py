print("---- HỆ THỐNG PHÂN LUỒNG BỆNH NHÂN ----")

# Nhập dữ liệu
name = input("Nhập họ và tên bệnh nhân: ").strip()
age_text = input("Nhập tuổi bệnh nhân: ")

# --- Kiểm tra lỗi tên ---
if name == "":
    print("LỖI: Tên không được để trống!")
    exit()

# --- Kiểm tra lỗi tuổi ---
# Kiểm tra xem tuổi có phải là số không
if not age_text.isdigit():
    print("LỖI: Tuổi phải là một số nguyên dương!")
    exit()

age = int(age_text)

# Kiểm tra tuổi phi logic
if age < 0 or age > 150:
    print("LỖI: Tuổi nằm ngoài phạm vi con người (0 - 150)!")
    exit()

# --- Phân luồng ---
if age < 6:
    category = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif age >= 80:
    category = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else:
    category = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt."

# --- In phiếu ---
print("\n---- PHIẾU KHÁM BỆNH ----")
print("Họ và tên:", name)
print("Tuổi:", age)
print("Phân luồng:", category)