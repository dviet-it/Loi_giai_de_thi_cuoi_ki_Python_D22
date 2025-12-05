#phan a
def is_harshad(n):
    sum_number = 0
    original_number = n
    while n != 0:
        sum_number += n % 10
        n //= 10

    if original_number % sum_number == 0:
        return True

    return False

#phan b
def get_frequency(path_to_file):
    #Doc file
    with open(path_to_file) as f:
        content = f.read()

    #Luu thanh mang
    content = content.split()

    dct = {}

    for nums in content:
        if nums.isdigit():
            n = int(nums)

            if is_harshad(n):
                #Luu tan so xuat hien cua so harshad vao dct
                if n not in dct:
                    dct[n] = 1
                else:
                    dct[n] += 1
    
    return dct