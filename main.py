employees_list = [
    {
        "id": 101,
        "name": "Lê Thanh S",
        "salary": 10000.00
    },
    {
        "id": 102,
        "name": "Trần Văn D",
        "salary": 9000.00
    }
]

while True:
    print("="*40)
    print("QUẢN LÝ NHÂN SỰ - STAFF MANAGER")
    print("="*40)
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Xóa nhân viên khỏi hệ thông")
    print("4. Thoát chương trình")
    print("="*40)
    choice = input("Nhập chức năng: ")

    match choice:
        case '1':
            is_run_while = True
            while is_run_while:
                new_name = input("Nhập tên nhân viên mới: ")
            
                if not new_name:
                    print("Tên không được để trống")
                    continue

                new_salary = int(input("Nhập lương nhân viên mới: "))

                if new_salary < 0:
                    print("Lương phải là số dương")
                    continue
                
                new_employee = [
                    {
                        "id": int(employees_list["id"] + 1),
                        "name": new_name,
                        "salary": new_salary
                    }
                ]

                employees_list.append(new_employee)
                print("Thêm nhân viên thành công")
            

        case '2':
            if len(employees_list) == 0:
                print("Chưa có dữ liệu nhân sự")
            else:
                print(f"ID         | TÊN NHÂN VIÊN      |  MỨC LƯƠNG")
                print("-"*40)
                for item in employees_list:
                    print(f"{item["id"]}       | {item["name"]}       |  {item["salary"]}")
                
        case '3':
            remove_id = int(input("Nhập ID cần xóa: "))
            for item in employees_list:
                if remove_id == item["id"]:
                    employees_list.remove(item)
                    print("Đã xóa thành công")
                    break
            else:
                print("Không tìm thấy nhân viên để xóa")

        case '4':
            break
            
        case _:
            print("Lựa chọn không hợp lệ")
            break

