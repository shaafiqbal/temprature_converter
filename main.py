import tkinter as tk

root = tk.Tk()
root.title("Temperature Converter")
root.geometry("300x200")

temp_var = tk.StringVar()

entry = tk.Entry(root, textvariable=temp_var, font=("Arial", 14))
entry.pack(pady=20)

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

def c_to_f():
    celsius = float(temp_var.get())
    fahrenheit = (celsius * 9/5) + 32
    result_label.config(text=f"{fahrenheit:.2f} °F")

def f_to_c():
    fahrenheit = float(temp_var.get())
    celsius = (fahrenheit - 32) * 5/9
    result_label.config(text=f"{celsius:.2f} °C")

btn_c_to_f = tk.Button(root, text="C to F", command=c_to_f, font=("Arial", 12))
btn_c_to_f.pack(side=tk.LEFT, padx=20, pady=20)
btn_f_to_c = tk.Button(root, text="F to C", command=f_to_c, font=("Arial", 12))
btn_f_to_c.pack(side=tk.RIGHT, padx=20, pady=20)
root.mainloop()    