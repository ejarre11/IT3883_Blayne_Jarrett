# Program Name: ProgramA.py
# Course: IT3883/Section01
# Student Name: Blayne Jarrett
# Assignment #: Lab4
# Due Date: 10/26/2025
import socket

host, port = "127.0.0.1", 40001

with socket.create_connection((host, port)) as s:
    s.sendall(input("Enter a string to send: ").encode())
    print("Received from Program B:", s.recv(1024).decode())

