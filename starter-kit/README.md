starter-kit/
bai_lam_pha1.md
bai_lam_pha2.md
phonedoc/
phan_tich.py
hang_doi.py
lich_bao_hanh. py
de_quy.py
test_roi_hang.py
kiem_chung.py
tu kiem_tra.py

3.2 Quy ước chung
· Chỉ viết mã ở các chỗ có chú thích # HOAN_THIEN, # PHA_2 (xoá dòng pass đi
kèm) và trong hàm la_doi_xung (# SUA_LOI). Được thêm hàm phụ trong cùng
file; không đổi tên file, lớp, hàm, thuộc tính.
· Được dùng các phương thức ghi "Có sẵn" trong starter-kit và các thao tác có sẵn
của list, chuỗi. LinkedQueue phải lưu dữ liệu bằng các Node nối qua head,
tail, không dùng list hay deque bên trong. Không dùng thư viện ngoài thư viện
chuẩn (trừ pytest).
· Mỗi máy được ghi bng mã bảo hành (chuỗi), ví dụ "BH- 305".
. Lệnh trong đề viết cho Windows; trên macOS thay python băng python3. Chạy
python tu_kiem_tra. py trong thư mục phonedoc để tự kiểm tra nhanh (đạt
hết chưa chắc đã đủ điểm).
3.3 Quy trình 2 pha
Thời gian
Phút 0 đến 60
KHÔNG dùng AI
Phút 61 đến 90

Bài làm Pha 1
Bài làm Pha 2

Mục 4.1 (không sưả)
Mục 4.2 và 4.6
Muc 4.3 và 4.4
Muc 4.5
Muc 4.7
Mục 4.8 (không sưả)
Tự kiêm tra nhanh (không sưả)

Pha

1

2

Việc làm
Mục 4.1 đến 4.5. Câu trả lời chữ ghi
vào bai_lam_pha1.md.
Mục 4.6 đến 4.8, làm tiếp trên thư

Nộp bài
Commit lần 1 (Mục 4.9)

Commit lần 2 và nộp

---------------------------
· Pha 1: tåt GitHub Copilot, mọi tiện ích AI trong VS Code và không mở trang web
AI.
· Pha 2: được dùng một hoặc nhiều công cụ ChatGPT, Claude, Gemini trên trình
duyệt, mở bao nhiêu cuộc trò chuyện cũng được; không dùng Copilot hay AI trong
VS Code. Cuối pha dán link chia sẻ (Share) của mọi cuộc trò chuyện vào
bai_lam_pha2.md. Không đưa thông tin cá nhân thật vào AI.
· Mã do AI viết phải được bạn chạy thử vì Mục 4.6, 4.7 được chấm bằng dữ liệu
kiểm tra của giảng viên.

-----------------------------
· Ở Pha 2 được sửa tiếp code Pha 1 (ví dụ enqueue, dequeue để chạy thử
roi_hang), nhưng điểm Pha 1 vẫn tính theo commit lần 1. Mục 4.6 được chấm
trên một LinkedQueue cài đúng, nên lỗi ở Pha 1 không bị trừ lần nữa.

4. Yêu cầu nghiệp vụ
Phần mã được chấm trực tiếp trên các file trong phonedoc.
PHA 1 - KHÔNG DÙNG AI
4.1. Phân tích độ phức tạp
Mở phan_tich.py (không sửa). Với mỗi hàm tim_may, loc_trung, goi_het, ghi độ
phức tạp thời gian trong trường hợp xấu nhất theo n (số máy trong danh sách) bằng Big-
O, kèm một câu lý do chỉ ra vòng lặp hoặc thao tác quyết định độ phức tạp.
4.2. Hàng may cho kiểm tra
Hoàn thiện lớp LinkedQueue trong hang_doi.py: máy đến trước được kiểm tra trước.
is_empty, peek, to_list đã có sẵn.
· enqueue (value): thêm vào cuối hàng trong O(1) và tăng_size. Hàng đang
rỗng thì head và tail cùng trỏ tới node mới.
· dequeue (): lấy và trả về giá trị ở đầu hàng trong O(1), giảm_size. Hàng rỗng
thì báo IndexError ("hàng đợi rông") (gọi self.peek() hoặc chép dòng
raise trong peek () đều được). Lấy ra phần tử cuoi cùng thì head và tail đều
là None.
size(): trả về số phần tử trong O(1).
-----------------------------
4.3. Lịch bảo hành có nút Hoàn tác
Hoàn thiện lớp LichBaoHanh trong lich_bao_hanh.py. Mỗi thao tác đưoc ghi vao ngăn
xếp _lich_su: đặt lịch ghi bộ 2 phần tử ("dat", ma_bao_hanh ), huỷ lịch ghi bộ 3
phần tử ("huy", ma_bao_hanh, vi_tri). dat_bao_hanh đã có sẵn làm mẫu
(riêng dòng # HOAN_THIEN trong đó làm ở Mục 4.4).
· huy_bao_hanh (ma_bao_hanh ): xoa lan xuat hien dau tien của ma_bao_hanh
khỏi ds_bao_hanh, ghi ("huy", ma_bao_hanh, vi_tri) với vi_tri là chỉ số
trước khi xoá, rồi trả True. Không có ma_bao_hanh thì trả False và không ghi
gì.
. hoan_tac (): lấy thao tác gần nhất khỏi _lich_su, đưa danh sách về như trước
thao tác đó và trả về mã bảo hành. Thao tác đặt lịch thì bỏ mã bảo hành ở cuối
danh sách; thao tác huỷ lịch thì chèn mã bảo hành lại đúng vi_tri. _lich_su rỗng
thì trả None, danh sách giữ nguyên.
-------------------------------
4.4. Nút Làm lại
Làm tiếp trên lich_bao_hanh.py. Nút Làm lại thực hiện lại thao tác vừa hoàn tác, dùng
ngăn xếp _lam lai đã khai báo sẵn. (Mục 4.4 và 4.5 độc lập, nếu bí có thể làm 4.5
trước.)
. hoan_tac (): sau khi hoàn tác, đấy bộ thao tác vừa lấy ra vào _lam_lai.
· lam_lai(): lấy bộ ở đỉnh_lam_lai, làm lại trên ds_bao_hanh (đặt lịch: thêm
mã bảo hành vào cuối; huỷ lịch: bỏ phần tử ở vi_tri), đấy bộ đó vào _lich_su rồi
trả về mã bảo hành. _lam_lai rỗng thì trả None, danh sách giữ nguyên.
· dat_bao_hanh (tại dòng # HOAN_THIEN) và huy_bao_hanh (khi trả True): có
thao tác mới thì làm rong_lam_lai.
Lưu ý: trong lam_lai không gọi dat_bao_hanh, huy_bao_hanh, vì hai hàm này
ghi thêm vào _lich_su và làm rỗng _lam lai. Không cần kiểm tra bộ thao tác có
khớp danh sách: bài chỉ được chấm qua các phương thức của LichBaoHanh nên bộ
luôn khớp; chỉ trả None khi ngăn xếp rỗng.
Ví dụ: đặt lịch X1, X2 - hoàn tác, danh sách [X1] - làm lại trả X2, danh sách [X1, X2]
- hoàn tác, danh sách [X1] - đặt lịch X3, danh sách [X1, X3] - làm lại trả None.
4.5. Đệ quy
Trong de_quy.py không dùng vòng lặp for/while, comprehension ([ ... for ... ]),
map(), reduce(), sum(). Dữ liệu chấm có tối đa 300 phần tử.
· a) Hoàn thiện tong_phi (ds_phi) trả về tổng các số trong list băng đệ quy. Ví
dụ tong_phi ([150, 200, 90]) trả 440, tong_phi ([]) trả 0.
· b) Hàm la_doi_xung (ma) kiểm tra mã giảm giá đọc xuôi và đọc ngược giống
nhau, nhưng bị lỗi với một số mã. Chạy thử với các mã đối xứng có độ dài chẵn và
lẻ, rồi ghi vào bai_lam_pha1.md: một mã gây lỗi, tên lỗi Python báo và nguyên
nhân. Sau đó sửa hàm cho đúng với mọi chuỗi, kể cả "" (trả True); chỉ sửa phần
trường hợp cơ sở, giữ cách làm đệ quy.
-----------------------------------
PHA 2 - ĐƯỢC DÙNG AI
4.6. Máy roi hàng chờ
Khách có thể lấy máy về khi đang chờ. Viết phương thức roi_hang (value) trong lớp
LinkedQueue:
· Bỏ node đầu tiên có giá trị value rồi trả True; các máy còn lại giữ nguyên thứ tự.
Không có value (kể cả hàng rỗng) thì trả False, hàng giữ nguyên.
· Sau khi bỏ, head, tail, _size phải đúng, kể cả khi máy rời hàng ở đầu hàng, ở
cuối hàng hoặc là máy duy nhất. Sau đó enqueue, dequeue vẫn chạy đúng.

4.7. Kiểm thử roi_hang với pytest
Trong test_roi_hang.py, viết thân 2 hàm test (xoá dòng assert False có sẵn). Mỗi
hàm tạo hàng đợi mới, gọi roi_hang và có ít nhất một assert.
. test_roi_may_cuoi_hang: thêm 3 máy, cho máy cuối rời hàng, thêm 1 máy
mới; kiểm tra thứ tự các máy trong hàng.
. test_roi_may_dau_hang: thêm 2 máy, cho máy đầu rời hàng; kiểm tra gia trị
roi_hang trả về và máy được dequeue () tiếp theo.
Test phải xanh với roi_hang đúng và đỏ với bản cài sai của giảng viên, nên cần kiểm
tra cả thứ tự các máy, không chỉ giá trị True. Chạy python -m pytest -q
test_roi_hang. py và dán kết quả vào bai_lam_pha2.md.
4.8. Kiểm chứng và phân tích
· a) Chạy python kiem_chung. py (không sửa). File chạy roi_hang với 4
trường hợp: TH1 hàng rỗng; TH2 hàng chỉ có 1 máy và máy đó rời hàng; TH3
máy cuối rời hàng rồi thêm 1 máy mới; TH4 mã bảo hành không có trong hàng.
Dán toàn bộ kết quả vào bai_lam_pha2.md, ghi Đúng hoặc Sai cho từng trường
hợp so với Mục 4.6; nếu Sai thì ghi chỗ sai.
· b) roi_hang gồm hai bước: tìm node có giá trị value, rôi gỡ node đó (đã biết
node đứng trước). Ghi độ phức tạp xấu nhất của từng bước theo n (số máy trong
hàng) kèm một câu lý do. Nếu đổi sang danh sách liên kết đôi, độ phức tạp của cả
roi_hang có giảm không, vì sao?

------------------------
5. Thang điểm chi tiết
Nghiệp vụ
PHA 1
Phân tích độ phức
tạp
Hàng đợi
LinkedQueue

STT

1

Điểm
70
12

2

20

3

Lịch bảo hành có
Hoàn tác

12

4

Nút Làm lại

13

5

Đệ quy

Mô tả chi tiết nghiệp vụ

· Mỗi hàm: Big-O đúng 2; lý do đúng 2: 4 điểm/hàm x 3
hàm: 12
· enqueue vào hàng rỗng, head và tail cùng trỏ node mới: 3
· enqueue khi đã có phần tử, nối sau tail và cập nhật tail,
O(1): 4
· enqueue tăng_size: 1
· dequeue trả giá trị đầu hàng, head tiến lên: 3
. dequeue khi rỗng báo IndexError đúng thông báo: 3
· Lấy phần tử cuối cùng thì tail = None, thêm lại vẫn đúng: 3
· dequeue giảm _size: 1
. size() trå_size trong O(1): 2
· huy_bao_hanh đúng lần xuất hiện đầu tiên, trả True: 2
· huy_bao_hanh ghi đúng bộ ("huy", ma_bao_hanh, vi_tri): 2
· huy_bao_hanh mã bảo hành không có: trả False, không ghi
lịch sử: 1
· hoan_tac khi lịch sử rỗng trả None, danh sách giữ nguyên:
1
· hoan_tac thao tác đặt lịch: 3
· hoan_tac thao tác huỷ lịch, chèn lại đúng vị trí: 3
. hoan_tac đẩy đúng bộ thao tác vào _lam_lai: 2
· lam_lai thao tác đặt lịch, ghi lại vào_lich_su đúng một lần:
3
· lam_lai thao tác huỷ lịch, bỏ đúng vị trí: 3
· lam_lai rỗng trả None, danh sách giữ nguyên: 1
· Thao tác mới (đặt lịch, huỷ lịch) xoá hết các thao tác chờ
làm lại: 2
· Hoàn tác, làm lại xen kẽ nhiều lần vẫn đúng: 2
· tong_phi: trường hợp cơ sở list rỗng trả 0: 2
· tong_phi: bước đệ quy, kết quả đúng: 2
· tong_phi là đệ quy, không vòng lặp, comprehension, map,
reduce, sum: 2
· la_doi_xung: mã gây lỗi và tên lỗi: 2
· la_doi_xung: nguyên nhân đúng: 2
. la doi xung: sửa đung với moi đo dai ka cả chuỗi rang:

13

STT
6

Nghiệp vụ
Máy rời hàng chờ

Điểm
12

7

Kiểm thử với pytest

7

8

Kiểm chứng và phân
tích

6

9

Nộp bài

Mô tả chi tiết nghiệp vụ
· Máy ở giữa hàng: trả True, thứ tự còn lại đúng: 2
· Máy ở đầu hàng: head tiến lên: 2
· Máy ở cuối hàng: tail lùi về máy liền trước, thêm máy mới
vẫn đúng: 3
. Máy duy nhất: head và tail đều None: 2
· Không có máy hoặc hàng rỗng: trả False, hàng giữ nguyên:
1
· Mã bảo hành trùng: chỉ bỏ lần xuất hiện đầu tiên: 1
· _size giảm đúng: 1
· test_roi_may_cuoi_hang xanh trên bản đúng, đỏ trên bản
quên cập nhật tail: 3
. test_roi_may_dau_hang xanh trên bản đúng, đỏ trên bản bỏ
qua máy ở đầu hàng: 3
· Kết quả chạy pytest dán trong bai_lam_pha2.md: 1
· Link trò chuyện mở được: 1
· a) Kết quả dán là kết quả thật của mã đã nộp: 1
· a) Nhận xét Đúng/Sai đúng, chỉ đúng chỗ sai: 0,5
điểm/trường hợp x 4: 2
· b) Bước tìm: Big-O và lý do đúng: 1
· b) Bước gỡ node và câu danh sách liên kết đôi đúng: 1
· Repository đúng tên, nộp link lên Portal: 1
· Có commit lần 1 với bài Pha 1 trước mốc Pha 1: 2
· Upload đủ file, đúng tầng thư mục, không có
_pycache, .pytest_cache; hai file bai lam đien đủ thông
tin đầu bài: 2

5

Tổng cộng

100