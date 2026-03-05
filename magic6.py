import cv2
from cvzone.HandTrackingModule import HandDetector
import tkinter as tk
from datetime import datetime
import requests
from PIL import Image, ImageTk

API_KEY = "35be470b507f4552a72181455252301"
LOCATION = "Pune"

detector = HandDetector(maxHands=2, detectionCon=0.8)

def fetch_weather():
    
    try:
        url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={LOCATION}&aqi=no"
        response = requests.get(url)
        data = response.json()

        if "current" in data:
            temperature = data["current"]["temp_c"]
            weather_condition = data["current"]["condition"]["text"]
            return f"{LOCATION}: {temperature}°C, {weather_condition}"
        else:
            return "Weather data not available"
    except Exception as e:
        return "Error fetching weather data"

def update_time_and_date():
    now = datetime.now()
    time_string = now.strftime("%H:%M:%S")
    date_string = now.strftime("%A, %d %B %Y")

    time_label.config(text=time_string)
    date_label.config(text=date_string)
    root.after(1000, update_time_and_date)

def update_weather():
    
    weather_info = fetch_weather()
    weather_label.config(text=weather_info)
    root.after(600000, update_weather)

def update_camera():
    
    success, frame = cap.read()
    if success:
        frame = cv2.flip(frame, 1) 
        hands, img = detector.findHands(frame) 

        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img_pil = Image.fromarray(img)
        imgtk = ImageTk.PhotoImage(image=img_pil)

        camera_label.imgtk = imgtk
        camera_label.config(image=imgtk)

    camera_label.after(10, update_camera)

root = tk.Tk()
root.title("MagicMirror with Hand Tracking")
root.configure(bg="black")
root.attributes("-fullscreen", True)  
root.bind("<Escape>", lambda e: root.destroy())  

top_left_frame = tk.Frame(root, bg="black")
top_left_frame.pack(side="top", anchor="nw", padx=20, pady=20)

time_label = tk.Label(top_left_frame, font=("Helvetica", 36), fg="white", bg="black")
time_label.pack(anchor="w")

date_label = tk.Label(top_left_frame, font=("Helvetica", 24), fg="white", bg="black")
date_label.pack(anchor="w")

weather_label = tk.Label(top_left_frame, font=("Helvetica", 18), fg="white", bg="black")
weather_label.pack(anchor="w")

camera_label = tk.Label(root, bg="black")
camera_label.pack(expand=True)

cap = cv2.VideoCapture(0)
update_time_and_date()
update_weather()
update_camera()

root.mainloop()
cap.release()
cv2.destroyAllWindows()