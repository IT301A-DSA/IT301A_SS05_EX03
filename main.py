"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, clean, normalize, is_valid, check_digit, invalid_codes, receive

GOODBYE = "Đã đóng ca nhận hàng. Tạm biệt!"


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("--- Kiểm tra mã vận đơn ---")
    print("1. Kiểm tra một mã")
    print("2. Tính chữ số kiểm tra cho 9 chữ số đầu")
    # Lựa chọn đọc và so sánh dưới dạng chuỗi: gõ chữ vào cũng không làm chương trình dừng.
    choice = input("Chọn (1-2): ").strip()
    if choice == "1":
        # normalize ném ValueError nếu sai dạng; main() sẽ bắt và in "Lỗi: ...".
        code = normalize(input("Nhập mã vận đơn: "))
        if is_valid(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")
    elif choice == "2":
        # Làm sạch trước để người dùng gõ có dấu cách/gạch ngang vẫn được.
        body = clean(input("Nhập 9 chữ số đầu: "))
        # check_digit ném ValueError("Cần đúng 9 chữ số") nếu body không phải đúng 9 chữ số.
        digit = check_digit(body)
        print(f"Mã đầy đủ: JT{body}{digit}")
    else:
        print("Lựa chọn không hợp lệ.")


def receive_parcel(parcels):
    """Chức năng 2: đọc mã và tên (đọc cả hai rồi mới xử lý), nhận đơn vào danh sách parcels."""
    code_text = input("Nhập mã vận đơn: ")
    name = input("Nhập tên người nhận: ")
    parcel = receive(parcels, code_text, name)
    print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")


def check_batch():
    """Chức năng 3: đọc một dòng nhiều mã cách nhau bằng dấu phẩy, in số mã hợp lệ và danh sách mã sai."""
    line = input("Nhập các mã, cách nhau bằng dấu phẩy: ")
    # Bỏ các ô trống (ví dụ dấu phẩy thừa ở cuối dòng): ô trống không phải là một mã.
    codes = [piece for piece in line.split(",") if piece.strip() != ""]
    if len(codes) == 0:
        raise ValueError("Chưa nhập mã nào")
    bad_codes = invalid_codes(codes)
    print(f"Hợp lệ {len(codes) - len(bad_codes)}/{len(codes)} mã.")
    if len(bad_codes) == 0:
        print("Không có mã sai.")
    else:
        print("Mã sai: " + ", ".join(bad_codes))


def show_parcels(parcels):
    """Chức năng 4: in các đơn đã nhận, mỗi đơn một dòng "<số thứ tự>. <mã> | <người nhận>"."""
    if len(parcels) == 0:
        print("Chưa có đơn nào.")
        return
    print(f"--- Đơn đã nhận ({len(parcels)}) ---")
    for index, parcel in enumerate(parcels, start=1):
        print(f"{index}. {parcel[0]} | {parcel[1]}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                check_menu()
            elif choice == "2":
                receive_parcel(parcels)
            elif choice == "3":
                check_batch()
            elif choice == "4":
                show_parcels(parcels)
            elif choice == "5":
                print(GOODBYE)
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            # Mọi lỗi dữ liệu của nghiệp vụ đều là ValueError: in thông báo rồi quay lại menu.
            print(f"Lỗi: {error}")
        except RecursionError:
            # Các hàm đệ quy có giới hạn độ sâu (~1000): dòng nhập dài bất thường thì báo lỗi chứ không dừng.
            print("Lỗi: Dữ liệu nhập quá dài")
        except (EOFError, KeyboardInterrupt):
            # Hết dữ liệu nhập (Ctrl+D) hoặc bấm Ctrl+C: thoát êm như chức năng 5.
            print()
            print(GOODBYE)
            break


if __name__ == "__main__":
    main()