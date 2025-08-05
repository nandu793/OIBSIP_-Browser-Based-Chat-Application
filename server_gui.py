import socket
import threading
import tkinter as tk
from tkinter.scrolledtext import ScrolledText

HOST = '127.0.0.1'
PORT = 55555
clients = []

# Server socket setup
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

def broadcast(msg):
    for client in clients:
        try:
            client.send(msg)
        except:
            client.close()
            clients.remove(client)

def handle_client(client):
    while True:
        try:
            msg = client.recv(1024)
            broadcast(msg)  # ✅ Send to all clients, including sender
            log_message(msg.decode())
        except:
            if client in clients:
                clients.remove(client)
            client.close()
            break

def accept_connections():
    while True:
        client, addr = server.accept()
        clients.append(client)
        threading.Thread(target=handle_client, args=(client,), daemon=True).start()
        log_message(f"[CONNECTED] {addr}")

def log_message(msg):
    chat_box.config(state='normal')
    chat_box.insert(tk.END, msg + "\n")
    chat_box.config(state='disabled')
    chat_box.see(tk.END)

# GUI setup
root = tk.Tk()
root.title("Chat Server")

chat_box = ScrolledText(root, state='disabled', width=50, height=20)
chat_box.pack(padx=10, pady=10)

threading.Thread(target=accept_connections, daemon=True).start()

root.mainloop()
