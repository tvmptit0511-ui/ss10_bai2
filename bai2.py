playlist = []

while True:

    print("\n")

    print("====== MENU QUẢN LÝ DANH SÁCH PHÁT ======")

    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")

    print("=" * 50)

    choice = input("Nhập lựa chọn của bạn: ")

    # CHỨC NĂNG 1
    if choice == "1":

        print("\n----- THÊM BÀI HÁT -----")
        print("1. Thêm vào cuối danh sách")
        print("2. Chèn vào vị trí bất kỳ")

        sub_choice = input("Lựa chọn: ")

        if sub_choice == "1":

            song_name = input("Nhập tên bài hát: ")

            playlist.append(song_name)

            print("Đã thêm bài hát thành công!")
            print("Số bài hát hiện tại:", len(playlist))

        elif sub_choice == "2":

            song_name = input("Nhập tên bài hát: ")

            try:
                position = int(
                    input("Nhập vị trí muốn chèn: ")
                )

                if position < 1 or position > len(playlist) + 1:
                    print("Vị trí không hợp lệ.")
                else:
                    playlist.insert(position - 1, song_name)

                    print("Đã chèn bài hát thành công!")
                    print("Số bài hát hiện tại:", len(playlist))

            except ValueError:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số nguyên"
                )

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số nguyên"
            )

    # CHỨC NĂNG 2

    elif choice == "2":

        if len(playlist) == 0:

            print("Danh sách phát hiện đang trống!")

        else:

            print("\n----- DANH SÁCH PHÁT -----")

            for i in range(len(playlist)):
                print(f"{i + 1}. {playlist[i]}")

    # CHỨC NĂNG 3
    
    elif choice == "3":

        if len(playlist) == 0:

            print("Danh sách phát hiện đang trống!")
            continue

        print("\n----- XÓA BÀI HÁT -----")
        print("1. Xóa theo tên bài hát")
        print("2. Xóa theo vị trí")

        sub_choice = input("Lựa chọn: ")

        if sub_choice == "1":

            song_name = input(
                "Nhập tên bài hát cần xóa: "
            )

            if song_name in playlist:

                playlist.remove(song_name)

                print(
                    f"Đã xóa bài hát '{song_name}' khỏi danh sách."
                )

            else:

                print(
                    "Không tìm thấy bài hát trong danh sách phát."
                )

        elif sub_choice == "2":

            try:

                position = int(
                    input("Nhập vị trí cần xóa: ")
                )

                if position < 1 or position > len(playlist):

                    print("Vị trí không hợp lệ.")

                else:

                    removed_song = playlist.pop(position - 1)

                    print(
                        f"Đã xóa bài hát '{removed_song}' khỏi danh sách."
                    )

            except ValueError:

                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số nguyên"
                )

        else:

            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số nguyên"
            )

    # CHỨC NĂNG 4

    elif choice == "4":

        if len(playlist) == 0:

            print("Danh sách phát hiện đang trống!")
            continue

        print("\n----- SẮP XẾP & TRÍCH XUẤT -----")
        print("1. Sắp xếp A-Z")
        print("2. Nghe thử 3 bài hát đầu tiên")

        sub_choice = input("Lựa chọn: ")

        if sub_choice == "1":

            playlist.sort()

            print("\nDanh sách sau khi sắp xếp:")

            for i in range(len(playlist)):
                print(f"{i + 1}. {playlist[i]}")

        elif sub_choice == "2":

            preview_list = playlist[:3]

            print("\n3 bài hát đầu tiên:")

            for i in range(len(preview_list)):
                print(f"{i + 1}. {preview_list[i]}")

        else:

            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số nguyên"
            )

    # CHỨC NĂNG 5

    elif choice == "5":

        print(
            "\nCảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!"
        )

        break


    # MENU SAI

    else:

        print(
            "Lựa chọn không hợp lệ, vui lòng nhập số nguyên"
        )