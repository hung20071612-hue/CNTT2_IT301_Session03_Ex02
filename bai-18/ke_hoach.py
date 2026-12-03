def money(amount):
    if amount < 0:
        return "-" + money(-amount)
    if amount < 1000:
        return str(amount)
    return money(amount // 1000) + "." + str(amount % 1000).zfill(3)


LIMIT_MONTHS = 600


def savings_schedule(balance, goal, monthly, step):
    if balance >= goal:
        return []

    lich = []
    so_du = balance
    muc_gop = monthly

    for thang in range(1, LIMIT_MONTHS + 1):
        if muc_gop > 0:
            so_du = so_du + muc_gop
        lich.append((thang, so_du))
        if so_du >= goal:
            return lich
        muc_gop = muc_gop + step

    return None


def months_needed(balance, goal, monthly, step):
    lich = savings_schedule(balance, goal, monthly, step)
    if lich is None:
        return None
    return len(lich)


def plan_message(balance, goal, monthly, step):
    if goal <= 0 or balance < 0:
        return "Dữ liệu không hợp lệ."
    if balance >= goal:
        return "Đã đủ mục tiêu."

    lich = savings_schedule(balance, goal, monthly, step)
    if lich is None:
        return "Không đạt mục tiêu trong 600 tháng, hãy tăng mức góp."

    so_thang, so_du_cuoi = lich[-1]
    gop_thang_cuoi = monthly + (so_thang - 1) * step
    return f"Cần {so_thang} tháng, tháng cuối góp {money(gop_thang_cuoi)}đ, số dư {money(so_du_cuoi)}đ."


if __name__ == "__main__":
    print(plan_message(1000000, 5000000, 800000, 0))
    print(plan_message(0, 10000000, 500000, 100000))
    print(savings_schedule(0, 2000000, 500000, 100000))
    print(plan_message(6000000, 5000000, 800000, 0))
    print(plan_message(0, 3000000, -200000, 100000))
    print(plan_message(0, 5000000, 0, 0))
    print(plan_message(0, 500000000, 100000, 0))
    print(plan_message(0, 0, 100000, 0))