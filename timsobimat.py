import random
import tkinter as tk

bi_mat =  "".join(random.sample("0123456789", 4))
so_lan  = 0
lich_su = ""

def doan_so():
    global so_lan, lich_su
    nhap = o_nhap.get().strip()

    if len(nhap) != 4 or not nhap.isdigit() or len(set(nhap)) != 4:
        nhan_ket_qua.config(text="Vui lòng nhập số có 4 chữ  số khác nhau!", fg="red")
        return

    so_lan += 1

    so_dung = 0
    dung_vi_tri = 0
    for i in range(4):
        if nhap[i] in bi_mat:
            so_dung += 1
        if nhap[i] == bi_mat[i]:
            dung_vi_tri += 1

    lich_su += f"lần {so_lan}: {nhap} - {so_dung} số đúng, {dung_vi_tri} số đúng vị trí\n"
    nhan_lich_su.config(text=lich_su)
    o_nhap.delete(0, tk.END)

    if dung_vi_tri == 4:
        nhan_ket_qua.config(text=f"Chúc mừng! Bạn đã đoán đúng số {bi_mat} sau {so_lan} lần.", fg="green")
    else:
        nhan_ket_qua.config(text=f"{so_dung} số đúng, {dung_vi_tri} số đúng vị trí.", fg="blue")
         
def  choi_lai():
    global bi_mat, so_lan, lich_su
    bi_mat = "".join(random.sample("0123456789", 4))
    so_lan = 0
    lich_su = ""
    o_nhap.delete(0, tk.END)
    nhan_ket_qua.config(text="Đã tạo cửa sổ mới. Hãy đoán số!", fg="black" )
    nhan_lich_su.config(text="")

cua_so = tk.Tk()
cua_so.title("Đoán số bí mật")
cua_so.geometry("360x450")

tk.Label(cua_so, text="TRÒ CHƠI ĐOÁN SỐ BÍ MẬT", font=("Arial", 12, "bold")).pack(pady=10)
tk.Label(cua_so, text="Nhập 4 chữ số khác nhau (ví dụ: 1234):").pack()

o_nhap = tk.Entry(cua_so, font=("Arial", 14), justify="center", width=10)
o_nhap.pack(pady=5)

tk.Button(cua_so, text="Kiểm tra", width=12, command=doan_so).pack(pady=5)
tk.Button(cua_so, text="Chơi lại", width=12, command=choi_lai).pack(pady=5)

nhan_ket_qua = tk.Label(cua_so, text="", font=("Arial", 10, "bold"))
nhan_ket_qua.pack(pady=8)

nhan_lich_su = tk.Label(cua_so, text="", justify="left")
nhan_lich_su.pack(pady=5)

cua_so.mainloop()