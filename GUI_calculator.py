import tkinter as tk
from simpleeval import simple_eval

# ボタンが押されたときの処理
def press(num):
    entry_field.insert(entry_field.index(tk.INSERT), str(num))


# =ボタンが押されたときの処理
def equalpress():
    try:
        result = str(simple_eval(entry_field.get()))
        entry_field.delete(0, tk.END)
        entry_field.insert(0, result)
    except:
        entry_field.delete(0, tk.END)
        entry_field.insert(0, "エラー")

# Cボタン（クリア）の処理
def clear():
    entry_field.delete(0, tk.END)


# GUIの構築
window = tk.Tk()
window.title("電卓アプリ")
window.geometry("300x400")

# ウィンドウ全体の背景色を設定
window.configure(bg="linen")


equation = tk.StringVar()

# 入力表示欄
entry_field = tk.Entry(window, textvariable=equation, font=("Arial", 20), bd=10, insertwidth=2, width=14, borderwidth=4)
entry_field.grid(row=0, column=0, columnspan=4)

entry_field.focus_set()

# ボタンの配置
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
    ('C', 5, 0)
]

# ボタン用のフレームを作成
button_frame = tk.Frame(window, bg="lightyellow")
button_frame.grid(row=1, column=0, columnspan=4, padx=10 )  # ← pack()の代わりにgrid()

# フレーム内のボタン配置（ここに追加！）
button_frame.grid_columnconfigure(0, weight=1)  # 左の余白
button_frame.grid_columnconfigure(1, weight=0)  # 実際のボタン列
button_frame.grid_columnconfigure(2, weight=1)  # 右の余白

# ボタンの配置（frame内にgrid）
for (text, row, col) in buttons:
    if text == '=':
        btn = tk.Button(button_frame, text=text, padx=20, width=2, pady=16, font=("Arial", 14), bg="gold", command=equalpress)
    elif text == 'C':
        btn = tk.Button(button_frame, text=text, padx=20, width=2, pady=16, font=("Arial", 14), bg="gold", command=clear)
    else:
        btn = tk.Button(button_frame, text=text, padx=20, width=2, pady=16, font=("Arial", 14), bg="gold", command=lambda t=text: press(t))
    btn.grid(row=row, column=col+1)


# キー入力の処理
def key_input(event):
    char = event.char
    if event.keysym in ["Left", "Right", "Up", "Down"]:
        # 標準処理に任せる
        return  # ← breakを返さない

    elif event.keysym == "BackSpace":
        pos = entry_field.index(tk.INSERT)
        current_text = entry_field.get()
        new_text = current_text[:max(pos-1, 0)] + current_text[pos:]
        entry_field.delete(0, tk.END)
        entry_field.insert(0, new_text)
        entry_field.icursor(max(pos-1, 0))
        
        return "break"
    
    elif event.keysym == "Delete":
        pos = entry_field.index(tk.INSERT)
        current_text = entry_field.get()
        if pos < len(current_text):  # 削除できる文字があるか確認
            new_text = current_text[:pos] + current_text[pos+1:]
            entry_field.delete(0, tk.END)
            entry_field.insert(0, new_text)
            entry_field.icursor(pos)  # ← カーソルはそのまま
            
        return "break"

    elif char in "0123456789+-*/.":
        entry_field.insert(entry_field.index(tk.INSERT), char)
        
        return "break"
    
    elif char == "\r":  # Enterキー
        try:
            result = str(simple_eval(entry_field.get()))
            entry_field.delete(0, tk.END)
            entry_field.insert(0, result)
        except:
            entry_field.delete(0, tk.END)
            entry_field.insert(0, "エラー")
            
        return "break"
    
    elif char.lower() == "c":
        entry_field.delete(0, tk.END)
        
        return "break"


# キーイベントを入力表示欄にバインド
entry_field.bind("<KeyPress>", key_input)


# アプリ起動
window.mainloop()