"""HÀM update_player_status(roster_list):
    Nhập player_id từ người dùng, thực hiện .strip().upper()
    Tìm kiếm player_id trong roster_list
    NẾU không tìm thấy:
        Ghi log WARNING "Failed to update player - Player ID not found"
        In thông báo lỗi và THOÁT HÀM
    NẾU tìm thấy:
        In thông tin hiện tại của tuyển thủ
        Hiển thị Menu lựa chọn: 1. Cập nhật lương | 2. Cập nhật trạng thái
        NẾU Chọn 1:
            VÒNG LẶP:
                BẮT ĐẦU THỬ:
                    Nhập lương mới
                    NẾU lương mới <= 0: Yêu cầu nhập lại số dương
                    NẾU Hợp lệ: Cập nhật vào dict; Ghi log INFO; THOÁT VÒNG LẶP
                BẮT LỖI ValueError: Yêu cầu nhập số thực
        NẾU Chọn 2:
            Hiển thị lựa chọn: 1. Active | 2. Benched
            Cập nhật trạng thái tương ứng; Ghi log INFO"""


import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


def find_player_by_id(roster_list: list, player_id: str) -> int:
    """Hàm phụ trợ tìm vị trí index của tuyển thủ qua ID (Mã rác xử lý bằng .strip().upper())."""
    clean_id = str(player_id).strip().upper()
    for index, player in enumerate(roster_list):
        if player.get("player_id", "").strip().upper() == clean_id:
            return index
    return -1


def calculate_actual_pay(player_dict: dict) -> float:
    """Hàm tính toán cốt lõi: Active nhận 100% lương, Benched nhận 50% lương."""
    if "salary" not in player_dict:
        raise KeyError("salary")
    
    status = player_dict.get("status", "Unknown")
    base_salary = float(player_dict["salary"])
    
    if status == "Active":
        return base_salary
    elif status == "Benched":
        return base_salary * 0.5
    else:
        return base_salary


def display_roster(roster_list: list) -> None:
    """Chức năng 1: Xem đội hình thi đấu hiện tại."""
    logging.info("Coach viewed the team roster.")
    
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<22} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 80)

    for player in roster_list:
        p_id = player.get("player_id", "Unknown")
        name = player.get("name", "Unknown")
        role = player.get("role", "Unknown")
        salary = f"{player.get('salary', 0.0):,}"
        status = player.get("status", "Unknown")

        display_name = f"{name} [DỰ BỊ]" if status == "Benched" else name
        print(f"{p_id:<8} | {display_name:<22} | {role:<15} | {salary:<12} | {status}")


def sign_player(roster_list: list) -> None:
    """Chức năng 2: Chiêu mộ tuyển thủ mới."""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip()
    
    if find_player_by_id(roster_list, player_id) != -1:
        clean_id = player_id.upper()
        print(f"\nLỗi: Mã tuyển thủ {clean_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {clean_id}")
        return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()

    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            if salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nLương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id.upper(),
        "name": name.title(),
        "role": role.title(),
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {new_player['name']}.")
    logging.info(f"Signed new player {new_player['name']} with salary {salary}")


def update_player_status(roster_list: list) -> None:
    """Chức năng 3: Cập nhật lương & Trạng thái thi đấu."""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip()
    idx = find_player_by_id(roster_list, player_id)

    if idx == -1:
        clean_id = player_id.upper()
        print(f"\nKhông tìm thấy tuyển thủ mang mã {clean_id}.")
        logging.warning(f"Failed to update player - Player ID {clean_id} not found")
        return

    player = roster_list[idx]
    print(f"\nTuyển thủ: {player.get('name')}")
    print(f"Vị trí: {player.get('role')}")
    print(f"Lương hiện tại: {player.get('salary', 0.0):,}")
    print(f"Trạng thái hiện tại: {player.get('status')}")

    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()

    if choice == "1":
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: ").strip())
                if new_salary <= 0:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                    continue
                break
            except ValueError:
                print("Lương phải là số thực hợp lệ. Vui lòng nhập lại.")
        
        old_salary = player["salary"]
        player["salary"] = new_salary
        print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player['player_id']}.")
        logging.info(f"Updated player {player['player_id']} salary from {old_salary} to {new_salary}")

    elif choice == "2":
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        
        old_status = player["status"]
        if status_choice == "1":
            player["status"] = "Active"
        elif status_choice == "2":
            player["status"] = "Benched"
        else:
            print("Lựa chọn sai trạng thái. Hủy thao tác cập nhật.")
            return
            
        print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player['player_id']}.")
        logging.info(f"Updated player {player['player_id']} status from {old_status} to {player['status']}")
    else:
        print("Chức năng cập nhật không hợp lệ.")


def generate_payroll_report(roster_list: list) -> None:
    """Chức năng 4: Báo cáo quỹ lương hàng tháng (Hỗ trợ Debugging & loại bỏ KeyError)."""
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}")
    print("-" * 80)
    
    total_payroll = 0.0
    has_error = False

    for player in roster_list:
        try:
            p_id = player.get("player_id", "Unknown")
            name = player.get("name", "Unknown")
            status = player.get("status", "Unknown")
            base_salary = player["salary"]
            
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            
            print(f"{p_id:<8} | {name:<15} | {status:<10} | {base_salary:<12,.1f} | {actual_pay:,.1f}")
        except KeyError:
            has_error = True
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logging.error("Missing key while generating payroll report: 'salary'")
            break

    print("-" * 80)
    if has_error:
        print("Tổng quỹ lương hàng tháng: 0.0")
    else:
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,}")
        logging.info(f"Generated monthly payroll report. Total: {total_payroll}")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            print("Hệ thống đóng thành công. Chào tạm biệt!")
            logging.info("System closed down cleanly.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")


if __name__ == "__main__":
    main()