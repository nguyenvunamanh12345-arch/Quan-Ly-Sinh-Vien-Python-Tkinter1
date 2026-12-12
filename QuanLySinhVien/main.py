import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
import database as db

class LoginApp:
    def __init__(self,root):
        self.root = root
        self.root.title("Đăng nhập hệ thông")
        self.root.geometry("360x220")
        self.root.resizable(False, False)

        db.init_db()

        self.frame = tk.Frame(self.root, padx=20, pady=20)
        self.frame.pack(expand = True, fill = "both")

        tk.Label(self.frame, text="ĐĂNG NHẬP HỆ THỐNG", font=("Arial",13,"bold")).grid(
            row=0, column=0, columnspan=2,pady=(0,15)
        )

        tk.Label(self.frame,text="Tài khoản:").grid(row=1, column=0,sticky="w",pady=5)
        self.entry_user = tk.Entry(self.frame,width=24)
        self.entry_user.grid(row=1, column=1,pady=5)
        self.entry_user.focus()

        tk.Label(self.frame,text = "Mật khẩu:").grid(row=2, column=0,sticky="w",pady=5)
        self.entry_pass = tk.Entry(self.frame,width=24,show="*")
        self.entry_pass.grid(row=2,column=1,pady=5)

        btn_login = tk.Button(
            self.frame,
            text="Đăng nhập",
            width = 15,
            bg="white",
            fg="black",
            command = self.handle_login
        )
        btn_login.grid(row=3,column=0,columnspan=2,pady=(15,0))

        self.root.bind("<Return>",lambda event: self.handle_login())

    def handle_login(self):
        username = self.entry_user.get().strip()
        password = self.entry_pass.get().strip()

        if not username or not password:
            messagebox.showwarning("Thiếu thông tin","Vui lòng nhập đủ tên tài khoản và mật khẩu")
            return
        if db.check_login(username,password):
            self.root.unbind("<Return>")
            self.frame.destroy()
            StudentApp(self.root,username)
        else:
            messagebox.showerror("Đăng nhập thất bại","Sai tên tài khoản hoặc(và) mật khẩu")
            self.entry_pass.delete(0, "end")

class StudentApp:
    def __init__(self,root,username):
        self.root = root
        self.username = username
        self.root.title("Quản Lý Sinh Viên - Python & SQLite")
        self.root.geometry("720x480")
        self.root.resizable(False, False)

        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(expand = True, fill = "both")

        self.create_widgets()
        self.load_data()

    def create_widgets(self):
        # Thanh hiển thị tài khoản & nút Đăng xuất
        header_frame = tk.Frame(self.main_frame)
        header_frame.pack(fill="x", padx=15, pady=(10, 0))

        tk.Label(header_frame, text=f"Xin chào: {self.username}", font=("Arial", 10, "bold")).pack(side="left")
        tk.Button(
            header_frame, text="Đăng xuất", width=10, bg="#607D8B", fg="white", command=self.handle_logout
        ).pack(side="right")

        # 1.Khung nhập thông tin
        form_frame = tk.LabelFrame(self.main_frame,text="Thông tin sinh viên",padx=10, pady=10)
        form_frame.pack(fill="x",padx=15,pady=10)

        tk.Label(form_frame, text="Mã SV:").grid(row=0, column=0,sticky="w",padx=5,pady=5)
        self.entry_masv = tk.Entry(form_frame,width=25)
        self.entry_masv.grid(row=0,column=1,padx=5,pady=5)

        tk.Label(form_frame, text="Họ và tên:").grid(row=0, column=2,sticky="w",padx=5,pady=5)
        self.entry_hoten = tk.Entry(form_frame,width=25)
        self.entry_hoten.grid(row=0,column=3,padx=5,pady=5)

        tk.Label(form_frame, text="Lớp:").grid(row=1, column=0,sticky="w",padx=5,pady=5)
        self.entry_lop = tk.Entry(form_frame,width=30)
        self.entry_lop.grid(row=1,column=1,padx=5,pady=5)

        tk.Label(form_frame, text="Điểm TB:").grid(row=1, column=2,sticky="w",padx=5,pady=5)
        self.entry_diem = tk.Entry(form_frame,width=30)
        self.entry_diem.grid(row=1,column=3,padx=5,pady=5)

        # 2. Khung nút chức năng và tìm kiếm

        btn_frame = tk.Frame(self.main_frame)
        btn_frame.pack(fill="x",padx=15,pady=5)

        tk.Button(btn_frame, text = "Thêm", width=9,bg="#4CAF50",fg="white",command=self.handle_add).pack(side="left",padx=3)
        tk.Button(btn_frame, text = "Sửa",width=9,bg="#2196F3",fg="white",command=self.handle_update).pack(side="left",padx=3)
        tk.Button(btn_frame, text = "Xóa",width=9,bg="#F44336",fg="white",command=self.handle_delete).pack(side="left",padx=3)
        tk.Button(btn_frame, text = "Làm mới",width=9,command=self.clear_form).pack(side="left",padx=3)
        tk.Button(btn_frame, text="Đổi mật khẩu", width=11, bg="#FF9800", fg="white", command=self.open_change_password).pack(side="left",padx=3)


        tk.Button(btn_frame, text = "Tìm kiếm", width=9,command=self.handle_search).pack(side="right",padx=3)
        self.entry_search = tk.Entry(btn_frame,width=22)
        self.entry_search.pack(side="right",padx=3)

        # 3. Bảng dữ liệu (Treeview)
        table_frame = tk.Frame(self.main_frame)
        table_frame.pack(fill="both",expand=True,padx=15,pady=10)

        columns = ("ma_sv","ho_ten","lop","diem_tb")
        self.tree = ttk.Treeview(table_frame,columns=columns,show="headings")
        self.tree.heading("ma_sv",text="Mã SV")
        self.tree.heading("ho_ten",text="Họ và tên")
        self.tree.heading("lop",text="Lớp")
        self.tree.heading("diem_tb",text="Điểm TB")

        self.tree.column("ma_sv",width=110,anchor="center")
        self.tree.column("ho_ten",width=250,anchor="center")
        self.tree.column("lop",width=140,anchor="center")
        self.tree.column("diem_tb",width=100,anchor="center")

        scrollbar = ttk.Scrollbar(table_frame,orient="vertical",command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left",fill="both",expand=True)
        scrollbar.pack(side="right",fill="y")

        self.tree.bind("<<TreeviewSelect>>",self.on_row_select)

    def load_data(self,rows=None):
        for item in self.tree.get_children():
            self.tree.delete(item)
        data = rows if rows is not None else db.get_all_students()
        for row in data:
            self.tree.insert('','end',values=row)
    def validate_input(self):
        ma_sv = self.entry_masv.get().strip()
        ho_ten = self.entry_hoten.get().strip()
        lop = self.entry_lop.get().strip()
        diem_str = self.entry_diem.get().strip()

        if not ma_sv or not ho_ten or not lop or not diem_str:
            messagebox.showwarning("Thiếu thông tin","Vui lòng nhập đầy đủ tất cả các trường!")
            return None
        try:
            diem_tb = float(diem_str)
            if diem_tb < 0 or diem_tb > 10:
                messagebox.showwarning("Sai định dạng","Điểm trung binhf phải nằm trong khoảng từ 0 đến 10")
                return None

        except ValueError:
            messagebox.showwarning("Sai định dạng","Điểm trung bình phải là một con số")
            return None
        return ma_sv, ho_ten, lop, diem_tb

    def handle_add(self):
        data = self.validate_input()
        if data is None:
            return
        try:
            db.add_student(*data)
            self.load_data()
            self.clear_form()
            messagebox.showinfo("Thành công","Đã thêm sinh viên mới")
        except sqlite3.IntegrityError:
            messagebox.showerror("Lỗi trùng mã",f"Mã sinh viên'{data[0]}' đã tồn tại!")

    def handle_update(self):
        data = self.validate_input()
        if data is None:
            return
        db.update_student(*data)
        self.load_data()
        self.clear_form()
        messagebox.showinfo("Thành công","Đã cập nhật thông tin sinh viên!")

    def handle_delete(self):
        ma_sv = self.entry_masv.get().strip()
        if not(ma_sv):
            messagebox.showwarning("Chưa chọn","Hãy chọn 1 sinh viên trên bảng để xóa")
            return
        if messagebox.askyesno("Xác nhận xóa",f"Bạn có chắc chan muốn xóa sinh viên mã '{ma_sv}'?"):
            db.delete_student(ma_sv)
            self.load_data()
            self.clear_form()

    def handle_search(self):
        keywords = self.entry_search.get().strip()
        if not(keywords):
            self.load_data()
        else:
            results = db.search_students(keywords)
            self.load_data(results)

    def on_row_select(self,event):
        selected = self.tree.focus()
        if not(selected):
            return
        values = self.tree.item(selected,"values")
        self.clear_form(reload_table=False)
        self.entry_masv.insert(0, values[0])
        self.entry_masv.config(state="disabled")
        self.entry_hoten.insert(0,values[1])
        self.entry_lop.insert(0,values[2])
        self.entry_diem.insert(0,values[3])

    def clear_form(self,reload_table=True):
        self.entry_masv.config(state="normal")
        self.entry_masv.delete(0,"end")
        self.entry_hoten.delete(0,"end")
        self.entry_lop.delete(0,"end")
        self.entry_diem.delete(0,"end")
        self.entry_search.delete(0,"end")
        if reload_table:
            self.load_data()

    def open_change_password(self):
        win = tk.Toplevel(self.root)
        win.title("Đổi mật khẩu")
        win.geometry("340x210")
        win.resizable(False, False)
        win.grab_set()  # Khóa cửa sổ chính cho đến khi đóng hộp thoại này

        frame = tk.Frame(win, padx=20, pady=15)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="Mật khẩu cũ:").grid(row=0, column=0, sticky="w", pady=5)
        entry_old = tk.Entry(frame, width=22, show="*")
        entry_old.grid(row=0, column=1, pady=5)
        entry_old.focus()

        tk.Label(frame, text="Mật khẩu mới:").grid(row=1, column=0, sticky="w", pady=5)
        entry_new = tk.Entry(frame, width=22, show="*")
        entry_new.grid(row=1, column=1, pady=5)

        tk.Label(frame, text="Nhập lại mới:").grid(row=2, column=0, sticky="w", pady=5)
        entry_confirm = tk.Entry(frame, width=22, show="*")
        entry_confirm.grid(row=2, column=1, pady=5)

        def submit():
            old_pw = entry_old.get().strip()
            new_pw = entry_new.get().strip()
            confirm_pw = entry_confirm.get().strip()

            if not old_pw or not new_pw or not confirm_pw:
                messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập đầy đủ các ô!", parent=win)
                return
            if new_pw != confirm_pw:
                messagebox.showerror("Lỗi", "Mật khẩu mới nhập lại không khớp!", parent=win)
                return
            if db.change_password(self.username, old_pw, new_pw):
                messagebox.showinfo("Thành công", "Đổi mật khẩu thành công!", parent=win)
                win.destroy()
            else:
                messagebox.showerror("Thất bại", "Mật khẩu cũ không chính xác!", parent=win)

        tk.Button(frame, text="Lưu mật khẩu", width=15, bg="#4CAF50", fg="white", command=submit).grid(
            row=3, column=0, columnspan=2, pady=(12, 0)
        )

    def handle_logout(self):
        if messagebox.askyesno("Xác nhận đăng xuất", "Bạn có chắc chắn muốn đăng xuất?"):
            self.main_frame.destroy()
            LoginApp(self.root)

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginApp(root)
    root.mainloop()