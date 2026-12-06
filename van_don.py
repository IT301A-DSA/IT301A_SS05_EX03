"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]

# Các hằng số mô tả dạng mã vận đơn: "JT" + 10 chữ số (9 chữ số đầu + 1 chữ số kiểm tra).
PREFIX = "JT"
BODY_LENGTH = 9
CODE_LENGTH = len(PREFIX) + BODY_LENGTH + 1

MSG_BAD_FORMAT = "Mã vận đơn phải gồm JT và 10 chữ số"


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def _all_ascii_digits(text):
    """Trợ giúp: text không rỗng và chỉ gồm các chữ số 0-9 (loại cả chữ số Unicode như "²", "٣")."""
    return text.isascii() and text.isdigit()


def _has_code_format(code):
    """Trợ giúp: code (đã làm sạch) có đúng dạng "JT" + 10 chữ số không."""
    return len(code) == CODE_LENGTH and code[:2] == PREFIX and _all_ascii_digits(code[2:])


def _is_good_code(text):
    """Trợ giúp: chuỗi người dùng gõ có là mã đúng dạng VÀ đúng chữ số kiểm tra không (không ném lỗi)."""
    try:
        return is_valid(normalize(text))
    except ValueError:
        return False


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    # Trường hợp cơ sở: chuỗi rỗng thì không còn gì để làm sạch.
    if text == "":
        return ""
    first = text[0]
    # Bước đệ quy: làm sạch phần còn lại (ngắn hơn đúng 1 ký tự).
    rest = clean(text[1:])
    # Ký tự đầu là dấu cách hoặc gạch ngang thì bỏ đi, ngược lại viết hoa rồi ghép với phần đã làm sạch.
    if first == " " or first == "-":
        return rest
    return first.upper() + rest


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: không còn chữ số nào thì tổng bằng 0.
    if digits == "":
        return 0
    value = int(digits[-1])
    if double:
        value = value * 2
        # Gấp đôi mà được số lớn hơn 9 thì trừ 9 (tương đương cộng hai chữ số của nó).
        if value > 9:
            value = value - 9
    # Bước đệ quy: bỏ chữ số cuối, chữ số kế bên trái có trạng thái gấp đôi ngược lại.
    return value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn.
    Body không đúng 9 chữ số thì báo ValueError("Cần đúng 9 chữ số")."""
    if len(body) != BODY_LENGTH or not _all_ascii_digits(body):
        raise ValueError("Cần đúng 9 chữ số")
    # Chữ số kiểm tra sẽ đứng cuối (vị trí 1, không gấp đôi) nên chữ số cuối của body ở vị trí 2: được gấp đôi.
    total = luhn_sum(body, True)
    # Cần thêm bao nhiêu để tổng chia hết cho 10 (phép % 10 ngoài cùng để 10 thành 0).
    return (10 - total % 10) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    code = clean(text)
    if not _has_code_format(code):
        raise ValueError(MSG_BAD_FORMAT)
    return code


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    # Phòng xa: mã chưa đúng dạng thì chắc chắn không hợp lệ (không để int() báo lỗi lạ).
    if not _has_code_format(code):
        return False
    # Bỏ tiền tố "JT"; chữ số cuối không gấp đôi (False). Tổng chia hết cho 10 là đúng.
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: list rỗng thì không có mã sai nào.
    if codes == []:
        return []
    first = codes[0].strip()
    # Bước đệ quy: tìm mã sai trong phần còn lại (ngắn hơn đúng 1 phần tử).
    rest = invalid_codes(codes[1:])
    # Mã đầu tốt thì bỏ qua; sai thì đặt lên đầu để giữ đúng thứ tự gốc.
    if _is_good_code(first):
        return rest
    return [first] + rest


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    # Kiểm tra lần lượt theo đúng thứ tự của đề; chỉ khi qua hết mới thay đổi danh sách.
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    if any(parcel[0] == code for parcel in parcels):
        raise ValueError(f"Mã {code} đã được nhận")
    receiver = name.strip()
    if receiver == "":
        raise ValueError("Người nhận không được để trống")
    parcel = [code, receiver]
    parcels.append(parcel)
    return parcel