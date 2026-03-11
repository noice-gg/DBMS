import tkinter as tk
from PIL import Image, ImageTk

from mission_gui import open_mission
from launch_gui import open_launch
from spacecraft_gui import open_spacecraft
from telemetry_gui import open_telemetry
from failure_gui import open_failure
from engineer_gui import open_engineer
from reports_gui import open_reports


def start_app():

    root = tk.Tk()
    root.title("🚀 Space Mission Control System")
    root.geometry("900x600")

    bg_image = Image.open("assets/space_bg.png")
    bg_image = bg_image.resize((900,600))
    bg_photo = ImageTk.PhotoImage(bg_image)

    canvas = tk.Canvas(root,width=900,height=600)
    canvas.pack(fill="both",expand=True)
    canvas.create_image(0,0,image=bg_photo,anchor="nw")

    title = tk.Label(
        root,
        text="SPACE MISSION CONTROL SYSTEM",
        font=("Arial",20,"bold"),
        fg="cyan",
        bg="black"
    )

    canvas.create_window(450,60,window=title)

    buttons = [
    ("Mission Management",open_mission),
    ("Launch Vehicles",open_launch),
    ("Spacecraft Control",open_spacecraft),
    ("Telemetry Monitoring",open_telemetry),
    ("Failure Management",open_failure),
    ("Engineer Management",open_engineer),
    ("Reports & Analytics",open_reports)
    ]

    y = 150

    for text,cmd in buttons:
        btn = tk.Button(root,text=text,width=25,height=2,command=cmd)
        canvas.create_window(450,y,window=btn)
        y += 60

    root.mainloop()