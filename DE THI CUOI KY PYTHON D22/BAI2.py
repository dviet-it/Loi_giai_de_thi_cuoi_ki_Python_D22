import math

def lam_tron(nums):
    return int(math.floor(nums + 0.5))

def tinh_tien_nuoc(m3, so_nguoi):
    m3_1_nguoi_dung = m3 / so_nguoi
    total = 0;

    if m3_1_nguoi_dung <= 4:
        total += m3_1_nguoi_dung * 9206
    elif m3_1_nguoi_dung >= 4 and m3_1_nguoi_dung <= 6:
        total += 4 * 9206 + (m3_1_nguoi_dung - 4) * 17725
    else:
        total += 4 * 9206 + 2 * 17725 + (m3_1_nguoi_dung - 6) * 19786

    return lam_tron(total * so_nguoi)

m3 = float(input())
so_nguoi = int(input())

print(tinh_tien_nuoc(m3, so_nguoi))