print('+========================================+')
print('|    HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK    |')
print('+========================================+')
while True:
    print('|1. Nhập và phân tích thông tin video|')
    print('|2. Chuẩn hóa tên tài khoản|')
    print('|3. Kiểm tra tính hợp lệ của hastag|')
    print('|4. Tìm kiếm và thay thế từ khóa trong mô tả|')
    print('|5. Thoát chương trình|')
    try:
        choose = int(input('Mời bạn chọn chức năng (1-5): '))
    except ValueError:
        print('Lỗi, lựa chọn không hợp lệ!')
        continue
    if choose == 1:
        name = input("Nhập tên tài khoản người đăng video: ")
        title = input("Nhập tiêu đề video: ")
        description = input("Nhập mô tả video: ")
        list_hastag = input("Danh sách hastag: ")
        new_name = name.strip()
        new_title = title.strip().title()
        new1_title = title.strip().lower()
        new2_title = title.strip().upper()
        new_des = description.strip()
        new_hastag = list_hastag.strip().split(",")
        len_des = len(new_des)
        count_hastag = len(new_hastag)
        print("Thống kê thông tin tài khoản")
        print(f"Tên tài khoản là: {new_name}")
        print(f"Tiêu đề sau khi chuẩn hóa là: {new_title}")
        print(f"Tiêu đề video viết thường là: {new1_title}")
        print(f"Tiêu đề video viết hoa là: {new2_title}")
        print(f"Mô tả video video là: {new_des}")
        print(f"Hastag của video là: {new_hastag}")
        print(f"Số lượng từ trong mô tả video là: {len_des}")
        print(f"Số lượng hastag trong video là: {count_hastag}")
    elif choose == 2:
        print(f"Tên tài khoản ban đầu là: {name}")
        ch_name = '@' + new_name
        print(f"Tên tài khoản sau khi chuẩn hóa là: {ch_name}")
    elif choose == 3:
        if list_hastag == "":
            print("Hastag không được rỗng")
        elif "#" not in list_hastag:
            print("Hashtag phải bắt đầu bằng ký tự #")
        elif count_hastag < 2:
            print("Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
        else:
            print("Hastag hợp lệ")
    elif choose == 4:
        find_word = input("Nhập từ khóa cần tìm kiếm: ")
        if find_word not in description:
            print("Không tìm thấy từ khóa")
        else:
            new_word = input("Nhập từ mới: ")
            title = title.replace(find_word,new_word)
            print(f"Tiêu đề mới là: {title}")
    elif choose == 5:
        print("Thoát chương trình......")
        break  