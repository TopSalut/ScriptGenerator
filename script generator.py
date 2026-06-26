from tkinter import *
from tkinter import ttk
import os
import pathlib,os.path
appdir = pathlib.Path(__file__).parent.resolve()

def clicked():
     os.rename("temp.txt", "output.bat")


def echo_clicked():
    echo_btn.pack_forget()
    echo_entry.pack(anchor="nw")
    echo_okay.pack()

def echo_okay_clicked():
    echo_okay.pack_forget()
    echo_entry.pack_forget()
    echo.pack(anchor="nw")
    echo_btn.pack(anchor="nw")
    text = echo_entry.get()
    file = "temp.txt"
    if os.path.exists(file):
        with open("temp.txt", "a") as file:
            file.write("@echo off\n")
            file.write("echo {}\n".format(text))
            file.write("pause\n")

    else:
        with open("temp.txt", "a") as file:
            file.write("@echo off\n")
            file.write("echo {}\n".format(text))
            file.write("pause\n")




root = Tk()
root.title("Генератор скриптов")
root.geometry("560x580")
root.iconbitmap(os.path.join(appdir,'icon.ico'))

echo = ttk.Label(text="Вывод текста в консоли")
echo.pack(anchor="nw")

echo_btn = ttk.Button(text="Добавить", command=echo_clicked)
echo_btn.pack(anchor="nw")

echo_okay = ttk.Button(text="ОК", command=echo_okay_clicked)
echo_entry = ttk.Entry()

compile_bat = ttk.Button(text="Создать Bat файл", command=clicked)
compile_bat.pack()


root.mainloop()