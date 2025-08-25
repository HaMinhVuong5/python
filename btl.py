import json

# ------------------ Lớp Sản Phẩm ------------------
class SanPham:
    def __init__(self, ma, ten, nha_cc, so_luong, gia):
        self.ma = ma
        self.ten = ten
        self.nha_cc = nha_cc
        self.so_luong = so_luong
        self.gia = gia

    def to_dict(self):
        return {
            "ma": self.ma,
            "ten": self.ten,
            "nha_cc": self.nha_cc,
            "so_luong": self.so_luong,
            "gia": self.gia
        }

    @staticmethod
    def from_dict(data):
        return SanPham(data["ma"], data["ten"], data["nha_cc"], data["so_luong"], data["gia"])


# ------------------ Lớp Quản Lý ------------------
class QuanLySanPham:
    def __init__(self):
        self.ds = []

    def khoi_tao(self):
        self.ds = []
        print("Danh sách đã được khởi tạo.")

    def danh_sach_rong(self):
        return len(self.ds) == 0

    def them_dau(self, sp):
        self.ds.insert(0, sp)

    def them_cuoi(self, sp):
        self.ds.append(sp)

    def sap_xep_gia(self):
        self.ds.sort(key=lambda x: x.gia)

    def hien_thi(self):
        if not self.ds:
            print(" Danh sách rỗng.")
        else:
            print("\n DANH SÁCH SẢN PHẨM:")
            for sp in self.ds:
                print(f"{sp.ma} | {sp.ten} | NCC: {sp.nha_cc} | SL: {sp.so_luong} | Giá: {sp.gia:.2f} VNĐ")

    def tong_gia_tri(self):
        return sum(sp.so_luong * sp.gia for sp in self.ds)

    def sp_gia_max(self):
        return max(self.ds, key=lambda x: x.gia, default=None)

    def sp_gia_min(self):
        return min(self.ds, key=lambda x: x.gia, default=None)

    def tim_ma(self, ma):
        return next((sp for sp in self.ds if sp.ma == ma), None)

    def tim_ten(self, ten):
        return [sp for sp in self.ds if ten.lower() in sp.ten.lower()]

    def xoa_ma(self, ma):
        truoc = len(self.ds)
        self.ds = [sp for sp in self.ds if sp.ma != ma]
        if len(self.ds) < truoc:
            print(" Đã xóa sản phẩm.")
        else:
            print(" Không tìm thấy mã.")

    def dem_san_pham(self):
        return len(self.ds)

    def ghi_file(self, ten_file):
        with open(ten_file, "w", encoding="utf-8") as f:
            json.dump([sp.to_dict() for sp in self.ds], f, ensure_ascii=False, indent=2)
        print(f" Đã ghi vào file {ten_file}")

    def doc_file(self, ten_file):
        try:
            with open(ten_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.ds = [SanPham.from_dict(sp) for sp in data]
            print(f" Đã đọc danh sách từ file {ten_file}")
        except FileNotFoundError:
            print(" File không tồn tại.")


#------------------ Hỗ Trợ Nhập Từ Bàn Phím ------------------
def nhap_san_pham():
    ma = input(" Nhập mã sản phẩm: ")
    ten = input(" Nhập tên sản phẩm: ")
    nha_cc = input(" Nhập nhà cung cấp: ")
    while True:
        try:
            so_luong = int(input(" Nhập số lượng: "))
            gia = float(input(" Nhập giá: "))
            break
        except ValueError:
            print("❗ Số lượng và giá phải là số.")
    return SanPham(ma, ten, nha_cc, so_luong, gia)


# ------------------ Menu ------------------
def menu():
    ql = QuanLySanPham()
    while True:
        print("\n--------- MENU QUAN LY SAN PHAM ---------")
        print("1. Khoi tao danh sach")
        print("2. Kiem tra danh sach co rong")
        print("3. Them san pham vao dau danh sach")
        print("4. Them san pham vao cuoi danh sach")
        print("5. Sap xep san pham theo gia")
        print("6. Hien danh sach sap xep gia")
        print("7. Tinh tong gia tri tat ca san pham")
        print("8. Tim san pham co gia cao nhat")
        print("9. Tim san pham co gia thap nhat")
        print("10. Tim san pham theo ma")
        print("11. Tim san pham theo ten")
        print("12. Xoa san pham theo ma")
        print("13. Hien thi danh sach")
        print("14. Dem so luong san pham")
        print("15. Xuat danh sach ra file")
        print("16. Doc danh sach tu file")
        print("0. Thoat")
        chon = input("👉 Nhap lua chon: ")

        if chon == '1':
            ql.khoi_tao()
        elif chon == '2':
            print(" Danh sách rỗng." if ql.danh_sach_rong() else "📦 Danh sách có dữ liệu.")
        elif chon == '3':
            sp = nhap_san_pham()
            ql.them_dau(sp)
        elif chon == '4':
            sp = nhap_san_pham()
            ql.them_cuoi(sp)
        elif chon == '5':
            ql.sap_xep_gia()
            print(" Đã sắp xếp theo giá.")
        elif chon == '6':
            ql.sap_xep_gia()
            ql.hien_thi()
        elif chon == '7':
            print(f" Tổng giá trị: {ql.tong_gia_tri():,.2f} VNĐ")
        elif chon == '8':
            sp = ql.sp_gia_max()
            if sp:
                print(f" Sản phẩm giá cao nhất: {sp.ten} ({sp.gia:.2f} VNĐ)")
            else:
                print(" Không có dữ liệu.")
        elif chon == '9':
            sp = ql.sp_gia_min()
            if sp:
                print(f" Sản phẩm giá thấp nhất: {sp.ten} ({sp.gia:.2f} VNĐ)")
            else:
                print(" Không có dữ liệu.")
        elif chon == '10':
            ma = input(" Nhập mã cần tìm: ")
            sp = ql.tim_ma(ma)
            if sp:
                print(f"🔍 {sp.ma} | {sp.ten} | NCC: {sp.nha_cc} | SL: {sp.so_luong} | Giá: {sp.gia:.2f}")
            else:
                print(" Không tìm thấy.")
        elif chon == '11':
            ten = input(" Nhập tên cần tìm: ")
            ds = ql.tim_ten(ten)
            if ds:
                for sp in ds:
                    print(f"- {sp.ma} | {sp.ten} | NCC: {sp.nha_cc} | SL: {sp.so_luong} | Giá: {sp.gia:.2f}")
            else:
                print(" Không có sản phẩm phù hợp.")
        elif chon == '12':
            ma = input(" Nhập mã cần xóa: ")
            ql.xoa_ma(ma)
        elif chon == '13':
            ql.hien_thi()
        elif chon == '14':
            print(f" Tổng số sản phẩm: {ql.dem_san_pham()}")
        elif chon == '15':
            ql.ghi_file("sanpham.json")
        elif chon == '16':
            ql.doc_file("sanpham.json")
        elif chon == '0':
            print(" Thoát chương trình.")
            break
        else:
            print(" Lựa chọn không hợp lệ.")


# ------------------ Chạy chương trình ------------------
if __name__ == "__main__":
    menu()
