import socket
import threading
import tkinter as tk
from tkinter import simpledialog
from tkinter.scrolledtext import ScrolledText

HOST = '127.0.0.1'
PORT = 55555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

nickname = ""

def receive():
    while True:
        try:
            msg = client.recv(1024).decode('utf-8')
            if msg:
                display_message(msg)
            else:
                break
        except:
            break

def send():
    msg = input_field.get()
    full_msg = f"{nickname}: {msg}"
    client.send(full_msg.encode('utf-8'))
    input_field.delete(0, tk.END)

def display_message(msg):
    def update_chat():
        chat_box.config(state='normal')
        chat_box.insert(tk.END, msg + "\n")
        chat_box.config(state='disabled')
        chat_box.see(tk.END)

    chat_box.after(0, update_chat)

# GUI setup
root = tk.Tk()
root.title("Chat Client")

chat_box = ScrolledText(root, state='disabled', width=50, height=20)
chat_box.pack(padx=10, pady=10)

input_frame = tk.Frame(root)
input_frame.pack(padx=10, pady=5)

input_field = tk.Entry(input_frame, width=40)
input_field.pack(side=tk.LEFT, padx=(0, 10))

send_button = tk.Button(input_frame, text="Send", command=send)
send_button.pack(side=tk.LEFT)

nickname = simpledialog.askstring("Nickname", "Enter your nickname:", parent=root)

# Start receive thread
threading.Thread(target=receive, daemon=True).start()

root.mainloop()
