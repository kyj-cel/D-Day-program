from datetime import datetime

#날짜계산
def get_dday(target_str):
    target = datetime.strptime(target_str, "%Y-%m-%d").date()
    today = datetime.today().date()
    diff = (target - today).days

    if diff > 0:
        return f"D-{diff}"
    elif diff == 0:
        return "D-Day"
    else:
        return f"D+{abs(diff)}"

#일정 등록
def main():
    # 목록 저장용
    to_do_list = []

    while True:
        print("\n1. 일정 추가  2. 목록 보기  3. 종료")
        choice = input("선택: ").strip()

        if choice == "1":
            title = input("할 일/기억할 일: ").strip()
            date_str = input("날짜 (YYYY-MM-DD): ").strip()

            try:
                dday = get_dday(date_str)
                to_do_list.append({
                    "title": title,
                    "date": date_str,
                    "dday": dday
                })
                print("추가되었습니다.")
            except ValueError:
                print("날짜 형식이 맞지 않습니다. YYYY-MM-DD 형태로 입력해주세요.")

        elif choice == "2":
            if not to_do_list:
                print("등록된 일정이 없습니다.")
                continue

            # 날짜 빠른 순으로 정렬
            to_do_list.sort(key=lambda x: x["date"])
            print("\n--- 내 D-Day 목록 ---")
            for i, item in enumerate(to_do_list, 1):
                print(f"{i}. {item['title']} | {item['date']} | {item['dday']}")

        elif choice == "3":
            break
        else:
            print("1, 2, 3 중에서 입력해주세요.")


if __name__ == "__main__":
    main()
