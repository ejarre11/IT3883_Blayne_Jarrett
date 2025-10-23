# Program Name: ProgramA.py
# Course: IT3883/Section01
# Student Name: Blayne Jarrett
# Assignment #: Lab4
# Due Date: 10/26/2025
import socket

host, port = "127.0.0.1", 40001

with socket.socket() as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((host, port))
    s.listen(1)
    print(f"Program B listening on {host}:{port}...")

    conn, addr = s.accept()
    with conn:
        print("Connected by", addr)
        data = conn.recv(1024)
        if data:
            conn.sendall(data.decode().upper().encode())

