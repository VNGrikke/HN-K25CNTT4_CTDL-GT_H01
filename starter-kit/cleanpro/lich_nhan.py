"""Mục 4.3 và 4.4: danh sách lịch nhận đồ trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichNhan:
    def __init__(self):
        self.ds_nhan = []              # mã đơn giặt theo thứ tự đặt trong lịch nhận đồ
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_nhan(self, ma_don_giat):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã đơn giặt vào cuối danh sách, ghi ("dat", ma_don_giat).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        self.ds_nhan.append(ma_don_giat)
        self._lich_su.push(("dat", ma_don_giat))
        self._lam_lai = ArrayStack()

    def huy_nhan(self, ma_don_giat):
        try:
            index = self.ds_nhan.index(ma_don_giat)
            self.ds_nhan.pop(index)
            self._lich_su.push(("huy", ma_don_giat, index))  # Dùng tuple ()
            self._lam_lai = ArrayStack()   # Xoá hết thao tác chờ làm lại
            return True
        except ValueError:
            return False

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None                    # Trả về None khi rỗng
        thao_tac = self._lich_su.pop()     # Có dấu ()
        if thao_tac[0] == "dat":
            self.ds_nhan.pop()
        else:
            self.ds_nhan.insert(thao_tac[2], thao_tac[1])
        self._lam_lai.push(thao_tac)       # Dùng push() thay vì append()
        return thao_tac[1]

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "dat":
            self.ds_nhan.append(thao_tac[1])
        else:
            self.ds_nhan.pop(thao_tac[2])
        self._lich_su.push(thao_tac)
        return thao_tac[1]