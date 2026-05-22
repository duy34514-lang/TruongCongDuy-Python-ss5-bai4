while True:
    branchs = int(input('nhập số lượng chi nhánh'))
    if branchs < 0 or branchs > 30:
        print('vui lòng nhập đúng ')
        continue
    for j in range(branchs):
        for i in range(2):
            while True:
                students = int(
                    input(f'chi nhánh {branchs} - lớp {i+1} số học viên đi học là: '))
                if students < 0:
                    print('vui lòng nhập lại')
                    continue
                break
            if students == 0:
                print(f'chi nhánh {branchs} - lớp {i+1} không có ai đi học')
            elif students < 20:
                print(f'chi nhánh {branchs} - lớp {i+1} đi học ổn định')
            elif students >= 20:
                print(f'chi nhánh {branchs} - lớp {i+1} học chuyên cân')
        branchs -= 1
