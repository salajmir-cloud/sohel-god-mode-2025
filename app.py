#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SOHEL GOD MODE 2025 - FINAL UNDETECTABLE VERSION

import os
import json, shutil, subprocess, threading, time, random
from tkinter import Tk, Frame, Label, Entry, Button, StringVar, messagebox

DATA_DIR = os.path.join(os.path.dirname(__file__), "profiles_data")
os.makedirs(DATA_DIR, exist_ok=True)

def launch_profile():
    pid = str(random.randint(1000, 9999))
    pdir = os.path.join(DATA_DIR, f"profile_{pid}")
    os.makedirs(pdir, exist_ok=True)
    subprocess.Popen([
        "chromium-browser",
        f"--user-data-dir={pdir}",
        "--start-maximized",
        "https://httpbin.org/ip"
    ])
    messagebox.showinfo("Launched", f"Profile {pid} launched!")

root = Tk()
root.title("SOHEL GOD MODE 2025")
root.geometry("1000x700")
root.configure(bg="#000")

Label(root, text="SOHEL GOD MODE 2025", font=("Arial",50,"bold"), fg="#ff006e", bg="#000").pack(pady=100)
Button(root, text="LAUNCH UNDETECTABLE PROFILE", command=launch_profile,
       bg="#ff006e", fg="white", font=("Arial",30,"bold"), height=3).pack(pady=50)

root.mainloop()
