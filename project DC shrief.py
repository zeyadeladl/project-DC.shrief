import tkinter as tk
from tkinter import messagebox

def gaussian_elimination(matrix, n, output_text):
    output_text.delete(1.0, tk.END)
    # تحويل المصفوفة لعائمة
    A = [[float(matrix[i][j].get()) for j in range(n+1)] for i in range(n)]
    
    # Forward Elimination
    for i in range(n):
        # Pivot check
        if A[i][i] == 0:
            for k in range(i+1, n):
                if A[k][i] != 0:
                    A[i], A[k] = A[k], A[i]
                    output_text.insert(tk.END, f"تم تبادل الصف {i+1} مع الصف {k+1} لجعل pivot غير صفر\n")
                    break
        # Eliminate below
        for j in range(i+1, n):
            if A[j][i] != 0:
                factor = A[j][i]/A[i][i]
                for k in range(i, n+1):
                    A[j][k] -= factor * A[i][k]
                output_text.insert(tk.END, f"تم جعل العنصر في الصف {j+1} والعمود {i+1} صفر عن طريق ضرب الصف {i+1} في {factor:.2f} وطرحه من الصف {j+1}\n")

    # Back Substitution
    x = [0 for _ in range(n)]
    for i in range(n-1, -1, -1):
        x[i] = A[i][n]
        for j in range(i+1, n):
            x[i] -= A[i][j]*x[j]
        x[i] /= A[i][i]
        output_text.insert(tk.END, f"تم حساب المتغير x{i+1} = {x[i]:.2f}\n")
    
    output_text.insert(tk.END, "\nالحل النهائي:\n")
    for i in range(n):
        output_text.insert(tk.END, f"x{i+1} = {x[i]:.2f}\n")

def create_matrix_inputs():
    try:
        n = int(num_entry.get())
        if n <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("خطأ", "ادخل رقم صحيح للمعادلات")
        return
    
    # تنظيف الإطار القديم
    for widget in matrix_frame.winfo_children():
        widget.destroy()
    
    global matrix_entries
    matrix_entries = []

    for i in range(n):
        row_entries = []
        for j in range(n+1):  # n coefficients + 1 constant
            e = tk.Entry(matrix_frame, width=5)
            e.grid(row=i, column=j, padx=5, pady=5)
            row_entries.append(e)
        matrix_entries.append(row_entries)

    solve_button = tk.Button(root, text="حل المعادلات", command=lambda: gaussian_elimination(matrix_entries, n, output_text))
    solve_button.pack(pady=10)

# واجهة المستخدم
root = tk.Tk()
root.title("حل المعادلات باستخدام Gaussian Elimination")

tk.Label(root, text="ادخل عدد المعادلات:").pack(pady=5)
num_entry = tk.Entry(root)
num_entry.pack(pady=5)

create_button = tk.Button(root, text="انشاء المصفوفة", command=create_matrix_inputs)
create_button.pack(pady=10)

matrix_frame = tk.Frame(root)
matrix_frame.pack()

output_text = tk.Text(root, height=20, width=60)
output_text.pack(pady=10)

root.mainloop()