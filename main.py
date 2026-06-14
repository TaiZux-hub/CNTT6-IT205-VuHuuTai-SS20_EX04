import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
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


def calculate_actual_pay(player):
    if player["status"] == "Benched":
        return player["salary"] * 0.5
    return player["salary"]


def display_roster(roster_list):
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        return
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(
        f"{'ID':<10}"
        f"{'Tên':<20}"
        f"{'Vị trí':<15}"
        f"{'Lương':<15}"
        f"{'Trạng thái'}"
    )
    for player in roster_list:
        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"
        name = player["name"]
        if status == "Benched":
            name += " [DỰ BỊ]"
        print(
            f"{player['player_id']:<10}"
            f"{name:<20}"
            f"{player['role']:<15}"
            f"{player['salary']:<15}"
            f"{status}"
        )
    logging.info("Coach viewed the team roster.")


def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    for player in roster_list:
        if player["player_id"] == player_id:
            print("Mã tuyển thủ đã tồn tại.")
            logging.warning(
                f"Failed to sign player - Duplicate player ID {player_id}"
            )
            return
    name = input("Nhập tên: ").title()
    role = input("Nhập vị trí: ").title()
    while True:
        try:
            salary = float(
                input("Nhập lương: ")
            )
            if salary <= 0:
                print("Lương phải lớn hơn 0")
                continue
            break
        except ValueError:
            print("Lương phải là số.")
            logging.warning(
                "Failed to sign player - Invalid salary input"
            )
    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print("Chiêu mộ thành công.")
    logging.info(
        f"Signed new player {name} with salary {salary}"
    )


def update_player_status(roster_list):
    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()
    for player in roster_list:
        if player["player_id"] == player_id:
            print("\n1. Cập nhật lương")
            print("2. Cập nhật trạng thái")
            choice = input("Chọn: ")
            if choice == "1":
                while True:
                    try:
                        new_salary = float(
                            input("Nhập lương mới: ")
                        )
                        if new_salary <= 0:
                            print("Lương phải >0")
                            continue
                        old_salary = player["salary"]
                        player["salary"] = new_salary
                        logging.info(
                            f"Updated player {player_id} salary "
                            f"from {old_salary} to {new_salary}"
                        )
                        print("Cập nhật thành công")
                        break
                    except ValueError:
                        print("Lương không hợp lệ")
            elif choice == "2":
                print("1. Active")
                print("2. Benched")
                status_choice = input("Chọn: ")
                if status_choice == "1":
                    player["status"] = "Active"
                elif status_choice == "2":
                    player["status"] = "Benched"
                print("Cập nhật thành công")
            return
    print("Không tìm thấy tuyển thủ.")
    logging.warning(
        f"Failed to update player - Player ID {player_id} not found"
    )


def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG ---")
    total = 0
    if len(roster_list) == 0:
        print("Đội hình trống")
        return
    for player in roster_list:
        try:
            actual_salary = calculate_actual_pay(player)
            total += actual_salary
            print(
                f"{player['player_id']:<10}"
                f"{player['name']:<15}"
                f"{player['status']:<10}"
                f"{player['salary']:<15}"
                f"{actual_salary}"
            )
        except KeyError as e:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logging.error(
                f"Missing key while generating payroll report: {e}"
            )
    print("-" * 60)
    print("Tổng quỹ lương:", total)
    logging.info(
        f"Generated monthly payroll report. Total: {total}"
    )


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH =====")
    print("1. Xem đội hình")
    print("2. Chiêu mộ tuyển thủ")
    print("3. Cập nhật")
    print("4. Báo cáo quỹ lương")
    print("5. Thoát")
    choice = input("Chọn: ")
    if choice == "1":
        display_roster(roster)
    elif choice == "2":
        sign_player(roster)
    elif choice == "3":
        update_player_status(roster)
    elif choice == "4":
        generate_payroll_report(roster)
    elif choice == "5":
        logging.info("System shutdown")
        print("Thoát hệ thống")
        break
    else:
        print("Lựa chọn không hợp lệ")