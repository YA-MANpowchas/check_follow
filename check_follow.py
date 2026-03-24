import json
import tkinter as tk
from tkinter import filedialog, messagebox
import webbrowser

# データ抽出
def extract_info(user):
    try:
        data = user["string_list_data"][0]

        username = data.get("value")
        if not username:
            href = data.get("href", "")
            username = href.rstrip("/").split("/")[-1]

        url = f"https://www.instagram.com/{username}/"

        return username, url
    except:
        return None, None


# 解析処理
def analyze():
    try:
        # フォロワー
        with open(followers_path, "r", encoding="utf-8") as f:
            followers_data = json.load(f)

        followers = set()
        for user in followers_data:
            name, _ = extract_info(user)
            if name:
                followers.add(name)

        # フォロー中
        with open(following_path, "r", encoding="utf-8") as f:
            following_data = json.load(f)

        following = []
        for user in following_data.get("relationships_following", []):
            name, url = extract_info(user)
            if name:
                following.append((name, url))

        # 差分
        global results
        results = [(n, u) for n, u in following if n not in followers]

        listbox.delete(0, tk.END)

        for i, (name, _) in enumerate(results, 1):
            listbox.insert(tk.END, f"{i}. {name}")

        messagebox.showinfo("完了", f"{len(results)}人見つかりました")

    except Exception as e:
        messagebox.showerror("エラー", str(e))


# URLを開く
def open_profile(event):
    selection = listbox.curselection()
    if selection:
        index = selection[0]
        webbrowser.open(results[index][1])


# ファイル選択
def select_followers():
    global followers_path
    followers_path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
    followers_label.config(text=followers_path)

def select_following():
    global following_path
    following_path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
    following_label.config(text=following_path)


# GUI作成
root = tk.Tk()
root.title("Instagram フォローチェックツール")
root.geometry("500x500")

followers_path = ""
following_path = ""
results = []

# UI
tk.Button(root, text="フォロワーJSON選択", command=select_followers).pack(pady=5)
followers_label = tk.Label(root, text="未選択")
followers_label.pack()

tk.Button(root, text="フォロー中JSON選択", command=select_following).pack(pady=5)
following_label = tk.Label(root, text="未選択")
following_label.pack()

tk.Button(root, text="解析開始", command=analyze).pack(pady=10)

listbox = tk.Listbox(root, width=60)
listbox.pack(pady=10, fill=tk.BOTH, expand=True)

listbox.bind("<Double-Button-1>", open_profile)

root.mainloop()