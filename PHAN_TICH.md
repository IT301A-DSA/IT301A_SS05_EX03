# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

Quy ước chung:

- Mọi dữ liệu nhập đều là **chuỗi (`str`)** đọc bằng `input()` và **không ép sang số**, nên gõ chữ vào ô "số" cũng không làm chương trình dừng.
- Hàm nghiệp vụ trong `van_don.py` không `input()`/`print()`; lỗi dữ liệu được báo bằng `ValueError("<thông báo>")`. `main()` bắt `ValueError`, in `Lỗi: <thông báo>` rồi quay về menu chính.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | lựa chọn (`str`), bỏ khoảng trắng hai đầu | chạy chức năng 1–5 tương ứng | `0`, `6`, chữ, dòng rỗng → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Kiểm tra mã – menu phụ | lựa chọn `1` hoặc `2` (`str`) | vào chức năng 1.1 hoặc 1.2 | khác `1`, `2` (ví dụ `3`) → `Lựa chọn không hợp lệ.` |
| 1.1 Kiểm tra một mã | mã vận đơn (`str`), cho phép dấu cách, gạch ngang, chữ thường: `jt 8402-1937-52` | `Mã JT8402193752 hợp lệ.` (in mã đã làm sạch). Đúng dạng nhưng sai Luhn: `Mã JT8402193753 sai chữ số kiểm tra.` | thiếu hoặc thừa chữ số (`JT12345`, `JT84021937520`), sai tiền tố (`VN…`), chữ `O` thay số `0`, rỗng → `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số` |
| 1.2 Tính chữ số kiểm tra | 9 chữ số đầu (`str`), cho phép dấu cách, gạch ngang: `260455901` | `Mã đầy đủ: JT2604559019` | khác 9 ký tự (`12345`), có chữ cái hoặc ký tự lạ, rỗng → `Lỗi: Cần đúng 9 chữ số` |
| 2. Nhận đơn | hai chuỗi: mã vận đơn rồi tên người nhận (đọc **cả hai** rồi mới xử lý) | `Đã nhận JT2604559019 cho Phạm Minh Thư. Có 4 đơn.` (đơn được thêm vào cuối danh sách, tên đã bỏ khoảng trắng hai đầu) | theo đúng thứ tự kiểm tra: sai dạng → `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; sai Luhn → `Lỗi: Mã vận đơn sai chữ số kiểm tra`; mã đã có → `Lỗi: Mã JT8402193752 đã được nhận`; tên rỗng/toàn dấu cách → `Lỗi: Người nhận không được để trống`. Mọi lỗi đều giữ nguyên danh sách |
| 3. Kiểm tra lô mã | một dòng nhiều mã cách nhau bằng dấu phẩy (`str`) | `Hợp lệ 2/4 mã.` rồi `Mã sai: JT12345, JT9999999990` (mã sai viết như người dùng gõ, đã bỏ khoảng trắng hai đầu, giữ thứ tự) | cả lô đều đúng → `Không có mã sai.`; dòng rỗng hoặc chỉ có dấu phẩy → `Lỗi: Chưa nhập mã nào`; ô trống giữa hai dấu phẩy (ví dụ dấu phẩy thừa cuối dòng) bị bỏ, không tính là mã |
| 4. Xem đơn đã nhận | không có | mỗi đơn một dòng `<số thứ tự>. <mã> \| <người nhận>`, ví dụ `4. JT2604559019 \| Phạm Minh Thư` | danh sách rỗng → `Chưa có đơn nào.` |
| 5. Thoát | không có | `Đã đóng ca nhận hàng. Tạm biệt!` rồi dừng | – |
| Bẫy chung | dòng nhập dài bất thường (hơn khoảng 990 ký tự, hoặc lô hơn khoảng 990 mã) vượt giới hạn độ sâu đệ quy của Python | – | `Lỗi: Dữ liệu nhập quá dài`, chương trình vẫn chạy tiếp. Hết dữ liệu nhập (Ctrl+D) hoặc Ctrl+C → thoát êm như chức năng 5 |

Các thông báo mà đề không quy định, do bài tự đặt: `Không có mã sai.`, `Lỗi: Chưa nhập mã nào`, `Chưa có đơn nào.`, `Lỗi: Dữ liệu nhập quá dài`, tiêu đề các menu phụ và lời nhắc nhập.

## 2. Luồng chương trình

Chương trình chính (`main`):

```
parcels ← make_parcels()                      # bản sao 3 đơn mẫu
lặp mãi:
    in menu chính
    thử:
        choice ← đọc một dòng, bỏ khoảng trắng hai đầu
        nếu choice = "1": check_menu()
        nếu choice = "2": receive_parcel(parcels)
        nếu choice = "3": check_batch()
        nếu choice = "4": show_parcels(parcels)
        nếu choice = "5": in lời chào; dừng vòng lặp
        ngược lại:        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
    bắt ValueError:               in "Lỗi: " + thông báo        # rồi quay lại đầu vòng lặp
    bắt RecursionError:           in "Lỗi: Dữ liệu nhập quá dài"
    bắt EOFError / KeyboardInterrupt: in lời chào; dừng vòng lặp
```

Các chức năng:

```
check_menu():
    đọc sub
    nếu sub = "1": code ← normalize(đọc mã)            # sai dạng → ValueError
                   nếu is_valid(code): in "Mã <code> hợp lệ."
                   ngược lại:          in "Mã <code> sai chữ số kiểm tra."
    nếu sub = "2": body ← clean(đọc 9 chữ số)
                   digit ← check_digit(body)            # không đúng 9 chữ số → ValueError
                   in "Mã đầy đủ: JT" + body + digit
    ngược lại:     in "Lựa chọn không hợp lệ."

receive_parcel(parcels):
    code_text ← đọc dòng; name ← đọc dòng               # đọc đủ hai dòng rồi mới xử lý
    parcel ← receive(parcels, code_text, name)
    in "Đã nhận <mã> cho <tên>. Có <số đơn> đơn."

check_batch():
    codes ← các ô của dòng nhập tách theo dấu phẩy, bỏ ô trống
    nếu codes rỗng: báo ValueError("Chưa nhập mã nào")
    bad ← invalid_codes(codes)
    in "Hợp lệ <len(codes) - len(bad)>/<len(codes)> mã."
    in "Mã sai: " + các mã trong bad nối bằng ", "  (hoặc "Không có mã sai.")

show_parcels(parcels):
    mỗi đơn, đánh số từ 1: in "<số>. <mã> | <người nhận>"
```

Thứ tự kiểm tra trong `receive` (danh sách chỉ bị thay đổi ở bước cuối cùng, nên lỗi nào cũng giữ nguyên danh sách):

```
code ← normalize(code_text)                  # 1. đúng dạng JT + 10 chữ số?
nếu không is_valid(code): báo lỗi            # 2. đúng chữ số kiểm tra?
nếu code đã có trong parcels: báo lỗi        # 3. chưa nhận bao giờ?
receiver ← name đã bỏ khoảng trắng hai đầu
nếu receiver rỗng: báo lỗi                   # 4. có người nhận?
thêm [code, receiver] vào cuối parcels; trả về đơn đó
```

Các bước của `normalize` và `is_valid`:

```
normalize(text): code ← clean(text); nếu không đúng dạng "JT" + 10 chữ số ASCII: báo lỗi; trả code
is_valid(code):  nếu không đúng dạng: trả False
                 trả luhn_sum(code bỏ "JT", False) chia hết cho 10
check_digit(body): body phải đúng 9 chữ số, nếu không báo lỗi
                   total ← luhn_sum(body, True)   # chữ số kiểm tra sẽ đứng cuối nên chữ số cuối của body bị gấp đôi
                   trả (10 - total mod 10) mod 10
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| clean | `text == ""` → trả `""` | lấy ký tự đầu `text[0]`, gọi `clean(text[1:])` cho phần còn lại; ký tự đầu là dấu cách hoặc gạch ngang thì trả phần còn lại, ngược lại trả `text[0].upper() + phần còn lại` | mỗi lần gọi chuỗi ngắn đi đúng 1 ký tự; độ dài là số nguyên không âm nên sau n lần chạm `""` (cơ sở) |
| luhn_sum | `digits == ""` → trả `0` | lấy chữ số cuối `digits[-1]`; nếu `double` thì nhân 2, lớn hơn 9 thì trừ 9; trả `giá trị + luhn_sum(digits[:-1], not double)` | mỗi lần gọi bỏ đúng 1 chữ số ở cuối nên chuỗi ngắn dần về `""` |
| invalid_codes | `codes == []` → trả `[]` | `first = codes[0].strip()`; `rest = invalid_codes(codes[1:])`; nếu `first` là mã tốt thì trả `rest`, ngược lại trả `[first] + rest` (mã sai đặt trước nên giữ đúng thứ tự gốc) | mỗi lần gọi list ngắn đi đúng 1 phần tử nên về `[]` sau len(codes) lần |

Chạy tay `luhn_sum("8402193752", False)`. Mỗi tầng xét chữ số cuối của chuỗi còn lại rồi gọi tiếp với `digits[:-1]` và `double` đảo ngược:

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| 1 (`"8402193752"`) | 2 | Không (`False`) | 2 |
| 2 (`"840219375"`) | 5 | Có | 5×2 = 10 > 9 → 10 − 9 = 1 |
| 3 (`"84021937"`) | 7 | Không | 7 |
| 4 (`"8402193"`) | 3 | Có | 3×2 = 6 |
| 5 (`"840219"`) | 9 | Không | 9 |
| 6 (`"84021"`) | 1 | Có | 1×2 = 2 |
| 7 (`"8402"`) | 2 | Không | 2 |
| 8 (`"840"`) | 0 | Có | 0×2 = 0 |
| 9 (`"84"`) | 4 | Không | 4 |
| 10 (`"8"`) | 8 | Có | 8×2 = 16 > 9 → 16 − 9 = 7 |
| 11 (`""`, cơ sở) | – | – | 0 |

Khi quay lui, mỗi tầng trả về `giá trị cộng + kết quả tầng dưới`: tầng 11 trả 0; tầng 10 trả 7; tầng 9 trả 4+7 = 11; tầng 8 trả 0+11 = 11; tầng 7 trả 2+11 = 13; tầng 6 trả 2+13 = 15; tầng 5 trả 9+15 = 24; tầng 4 trả 6+24 = 30; tầng 3 trả 7+30 = 37; tầng 2 trả 1+37 = 38; tầng 1 trả 2+38 = **40**.

Tổng 40 chia hết cho 10, nên `JT8402193752` là mã hợp lệ. Kết quả này khớp với kiểm tra tự động (`luhn_sum("8402193752", False) == 40`).

## 4. Chi phí chép chuỗi khi cắt text[1:]

Gọi `clean` với chuỗi n ký tự. Lần gọi thứ k (k = 0, 1, …, n) nhận chuỗi dài n − k; nó cắt `text[1:]` để truyền xuống, và lát cắt này là **chuỗi mới** gồm n − k − 1 ký tự được chép ra. Lần gọi cuối (chuỗi rỗng) không cắt nữa. Tổng số ký tự phải chép:

```
(n − 1) + (n − 2) + … + 1 + 0 = n(n − 1)/2   →   O(n²)
```

Số liệu đếm thật bằng chương trình: n = 12 (`JT8402193752`) chép 66 ký tự; n = 17 (`" jt 8402-1937-52 "`) chép 136; n = 1000 chép 499 500, đúng bằng công thức.

Nhận xét thêm:

- Phép ghép `text[0].upper() + rest` khi quay lui cũng chép kết quả của tầng dưới, tối đa cỡ n(n + 1)/2 ký tự nữa. Cộng lại vẫn là O(n²), chỉ khác hằng số.
- Bộ nhớ: lúc đệ quy sâu nhất, mọi khung còn giữ biến `text` của mình nên đỉnh bộ nhớ cũng cỡ n²/2 ký tự.
- Với mã vận đơn (chỉ 12–17 ký tự) chi phí này không đáng kể. Muốn O(n) thì phải truyền thêm chỉ số vị trí (đổi tham số, đề không cho) hoặc dùng vòng lặp (đề cấm).
- `luhn_sum` cắt `digits[:-1]` nên cùng cỡ: n = 10 chép 45 ký tự.
- `invalid_codes` cắt `codes[1:]` của list chép **tham chiếu** chứ không chép chuỗi: lô m mã chép m(m − 1)/2 tham chiếu, lô 301 mã là 45 150, vẫn rất nhỏ so với giới hạn 2 giây của bài kiểm tra.
- Mỗi tầng đệ quy chiếm một khung ngăn xếp và Python mặc định giới hạn khoảng 1000 tầng. Vì vậy chuỗi hoặc lô dài hơn khoảng 990 phần tử sẽ gây `RecursionError`, và `main()` bắt lỗi này để báo `Lỗi: Dữ liệu nhập quá dài` thay vì dừng chương trình. Cũng vì giới hạn này, việc tìm mã trùng trong `receive` không viết đệ quy: nếu viết đệ quy thì bưu cục không thể nhận quá khoảng 990 đơn.