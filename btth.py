username = ""
video_title = ""
video_description = ""
hashtags_list = []

while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT VIDEO TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    print("============================================")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice == "1":
        print("\n--- CHỨC NĂNG 1: NHẬP DỮ LIỆU & THỐNG KÊ ---")
        
        raw_username = input("Nhập tên tài khoản: ")
        if not raw_username.strip():
            print("[LỖI] Tên tài khoản không được rỗng")
            continue
            
        raw_title = input("Nhập tiêu đề video: ")
        
        raw_description = input("Nhập mô tả video: ")
        if not raw_description.strip():
            print("[LỖI] Mô tả video không được rỗng")
            continue
            
        raw_hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
        
        username = raw_username.strip()
        video_title = " ".join(raw_title.strip().split()).title()
        video_description = raw_description.strip()
        
        hashtags_list = [h.strip() for h in raw_hashtags.split(",") if h.strip()]
        
        words_count = len(video_description.split())
        
        print("\n--- BÁO CÁO THỐNG KÊ VIDEO ---")
        print(f"Tên tài khoản: {username}")
        print(f"Tiêu đề chuẩn hóa: {video_title}")
        print(f"Mô tả chuẩn hóa: {video_description}")
        print(f"Độ dài mô tả (ký tự): {len(video_description)}")
        print(f"Số lượng từ trong mô tả: {words_count}")
        print(f"Danh sách hashtag: {', '.join(hashtags_list)}")
        print(f"Số lượng hashtag: {len(hashtags_list)}")
        print(f"Mô tả chữ thường: {video_description.lower()}")
        print(f"Mô tả chữ hoa: {video_description.upper()}")
        
    elif choice == "2":
        print("\n--- CHỨC NĂNG 2: CHUẨN HÓA TÊN TÀI KHOẢN ---")
        if not username:
            print("[THÔNG BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
            continue
            
        normalized_username = f"@{username.lower()}"
        print(f"Tên tài khoản ban đầu: \"{username}\"")
        print(f"Tên tài khoản sau khi được chuẩn hoá: \"{normalized_username}\"")
        
    elif choice == "3":
        print("\n--- CHỨC NĂNG 3: KIỂM TRA HASHTAG HỢP LỆ ---")
        if not username:
            print("[THÔNG BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
            continue
            
        chk_hashtag = input("Nhập một hashtag cần kiểm tra: ").strip()
        
        if not chk_hashtag:
            print("Lý do không hợp lệ: Hashtag không được rỗng")
        elif not chk_hashtag.startswith("#"):
            print("Lý do không hợp lệ: Hashtag phải bắt đầu bằng ký tự #")
        elif " " in chk_hashtag:
            print("Lý do không hợp lệ: Hashtag không được chứa khoảng trắng")
        elif len(chk_hashtag) < 2:
            print("Lý do không hợp lệ: Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
        elif not chk_hashtag[1:].isalnum() and "_" not in chk_hashtag[1:]:
            print("Lý do không hợp lệ: Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
        else:
            print("Hashtag hợp lệ")
            hashtags_list.append(chk_hashtag)
            print(f"Danh sách hashtag hiện tại của video: {', '.join(hashtags_list)}")
            
    elif choice == "4":
        print("\n--- CHỨC NĂNG 4: TÌM KIẾM VÀ THAY THẾ TỪ KHÓA ---")
        if not video_description:
            print("[THÔNG BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
            continue
            
        search_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")
        
        if search_keyword in video_description:
            appearances = video_description.count(search_keyword)
            video_description = video_description.replace(search_keyword, replace_keyword)
            print(f"Mô tả sau khi thay thế: {video_description}")
            print(f"Số lần từ khóa xuất hiện và đã thay thế: {appearances}")
        else:
            print(f"Từ khóa '{search_keyword}' không tồn tại trong mô tả video.")
            
    elif choice == "5":
        print("\nThoát chương trình")
        break
        
    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")