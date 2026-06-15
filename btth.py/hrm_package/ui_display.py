
def display_records(list):
    print("--- BẢNG CHẤM CÔNG ---\n"
          "Mã NV | Tên Nhân Viên         | Giờ Vào | Giờ Ra\n"
          "------------------------------------------------\n"
          )
    for i in list:
        if i["times"][1] == None:
            print(f"{i["id"]:<4}  | {i["name"]:<12}          | {i["times"][0]:<5}   | [Đang làm việc]")
        else:
            print(f"{i["id"]:<4}  | {i["name"]:<12}          | {i["times"][0]:<5}   | {i["times"][1]:<5}")
