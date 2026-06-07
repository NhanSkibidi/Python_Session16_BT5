er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]

def find_patient_index(patients, er_id):
    er_id = er_id.strip().upper()
    for idx, rec in enumerate(patients):
        if rec.startswith(er_id):
            return idx
    return -1

def extract_vital_value(vital_string):
    return float(vital_string.split(":")[1])

def display_dashboard(patients):
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
    else:
        print("--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")
        for idx, rec in enumerate(patients, start=1):
            er_id, name, hr, temp = rec.split("|")
            print(f"{idx}. [{er_id}] {name:<15} | Nhịp tim: {hr.split(':')[1]} bpm | Nhiệt độ: {temp.split(':')[1]} °C")
        print("-----------------------------------------------------------------")

def admit_patient(patients):
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")
    er_id = input("Nhập mã ER: ").strip().upper()
    if not er_id:
        print("Mã ER không được để trống!")
        return
    if find_patient_index(patients, er_id) != -1:
        print("Mã ca cấp cứu đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()
    if not name:
        print("Tên bệnh nhân không được để trống!")
        return

    try:
        hr = int(input("Nhập nhịp tim HR: "))
        if hr <= 0:
            raise ValueError
    except ValueError:
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
        return

    try:
        temp = float(input("Nhập nhiệt độ TEMP: "))
        if temp < 36.5:
            raise ValueError
    except ValueError:
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
        return

    new_record = f"{er_id}|{name}|HR:{hr}|TEMP:{temp}"
    patients.append(new_record)
    print("Tiếp nhận ca cấp cứu mới thành công!")

def update_vitals(patients):
    print("--- CẬP NHẬT LẠI SINH HIỆU ---")
    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()
    idx = find_patient_index(patients, er_id)
    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return
    parts = patients[idx].split("|")
    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Sinh hiệu hiện tại: {parts[2]} | {parts[3]}")
    print("Bạn muốn cập nhật:\n1. Nhịp tim HR\n2. Nhiệt độ TEMP")
    choice = input("Chọn loại sinh hiệu: ")
    if choice == "1":
        try:
            hr = int(input("Nhập nhịp tim mới: "))
            if hr <= 0:
                raise ValueError
            parts[2] = f"HR:{hr}"
            patients[idx] = "|".join(parts)
            print("Cập nhật nhịp tim thành công!")
        except ValueError:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
    elif choice == "2":
        try:
            temp = float(input("Nhập nhiệt độ mới: "))
            if temp < 36.5:
                raise ValueError
            parts[3] = f"TEMP:{temp}"
            patients[idx] = "|".join(parts)
            print("Cập nhật nhiệt độ thành công!")
        except ValueError:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")

def trigger_red_alert(patients):
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return
    critical = []
    for rec in patients:
        er_id, name, hr, temp = rec.split("|")
        hr_val = extract_vital_value(hr)
        temp_val = extract_vital_value(temp)
        if hr_val > 100 or temp_val >= 39.0:
            critical.append((er_id, name, hr_val, temp_val))
    if critical:
        print("!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")
        for idx, (er_id, name, hr_val, temp_val) in enumerate(critical, start=1):
            print(f"{idx}. [{er_id}] {name:<15} | HR: {hr_val} bpm | TEMP: {temp_val} °C | CẦN XỬ LÝ KHẨN CẤP")
        print("-----------------------------------------------------")
        print(f"Tổng số ca nguy kịch: {len(critical)}")
    else:
        print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")

def discharge_patient(patients):
    print("--- XUẤT VIỆN / CHUYỂN KHOA ---")
    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()
    if not er_id:
        print("Mã ER không được để trống!")
        return
    idx = find_patient_index(patients, er_id)
    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return
    name = patients[idx].split("|")[1]
    patients.pop(idx)
    print(f"Đã chuyển khoa thành công cho bệnh nhân {name}!")

def main():
    while True:
        print("""
===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====
1. Bảng theo dõi bệnh nhân
2. Tiếp nhận ca cấp cứu mới
3. Cập nhật lại sinh hiệu
4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch
5. Xuất viện / Chuyển khoa
6. Thoát chương trình
=================================================
""")
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            display_dashboard(er_patients)
        elif choice == "2":
            admit_patient(er_patients)
        elif choice == "3":
            update_vitals(er_patients)
        elif choice == "4":
            trigger_red_alert(er_patients)
        elif choice == "5":
            discharge_patient(er_patients)
        elif choice == "6":
            print("Kết thúc ca trực. Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-6!")

main()
