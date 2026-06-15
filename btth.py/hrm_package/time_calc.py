from datetime import datetime,timedelta
def evaluate_flex_time(list):
    for i in list:
        if i["times"][1] is None:
            continue
        start = datetime.strptime(i["times"][0],"%H:%M")
        end = datetime.strptime(i["times"][1],"%H:%M")
        limit = datetime.strptime("10:00","%H:%M")
        duration = end - start
        required_time = timedelta(hours = 9)
        if start > limit:
            print(f"{i["id"]} - Vi phạm: Đến muộn quá 90 phút.")
        elif duration < required_time:
            print(f"{i["id"]} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ")
        else:
            print(f"{i["id"]} - Hợp lệ: Hoàn thành ca làm việc.")