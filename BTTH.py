patient_name = input("Nhập tên bệnh nhân: ")
year_born = int(input("Nhập năm sinh: "))
sick_day = int(input("Nhập số ngày bị bệnh: "))
body_temperature = float(input("Nhập nhiệt độ cơ thể (°C)"))
costs = int(input("Nhập chi phí khám: "))

is_Correct_Input = True

if len(patient_name.strip()) == 0:
    print("Tên không được để trống")
    is_Correct_Input = False

if year_born < 1900 and year_born > 2026:
    print("Năm sinh không hợp lệ")
    is_Correct_Input = False

if sick_day < 0:
    print("Số ngày bị bệnh không hợp lệ")
    is_Correct_Input = False

if not (30 < body_temperature < 45):
    print("Nhiệt độ không hợp lệ")
    is_Correct_Input = False

if not (costs > 0):
    print("Chi phí khám không hợp lệ")
    is_Correct_Input = False



if is_Correct_Input == True:
    patient_age = 2026 - year_born
    surcharge = costs * 0.1
    total_cost = costs + surcharge

    status = ""
    if body_temperature > 38 and sick_day > 3:
        status = "Nguy hiểm"
    elif body_temperature > 38:
        status = "Sốt cao"
    elif body_temperature > 37.5:
        status = "Sốt nhẹ"
    else:
        status = "Bình thường"


    prioritize = ""
    if body_temperature > 38 and sick_day > 3:
        if patient_age > 60:
            prioritize = "Cấp cứu"
        else:
            prioritize = "Ưu tiên cao"
    else:
        prioritize = "Bình thường"


    cost_level = "Cao" if total_cost > 500000 else "Thấp"

    print("\n--- KẾT QUẢ ---")
    print(f"Tên: {patient_name}")
    print(f"Tuổi: {patient_age}")
    print(f"Nhiệt độ: {body_temperature} °C")
    print(f"Số ngày bệnh: {sick_day}")
    print(f"\nTình trạng: {status}")
    print(f"Mức độ ưu tiên: {prioritize}")
    print(f"\nTổng chi phí: {total_cost} VNĐ")
    print(f"Mức chi phí: {cost_level}")
else:
    print("\nThông tin nhập không hợp lệ nên không thể xuất kết quả!")