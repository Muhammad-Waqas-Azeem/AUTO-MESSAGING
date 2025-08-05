from selenium import webdriver
import pyautogui
import time

msg = "Uni aaeyga abhi???"
times = 100

# driver = webdriver.Chrome()
# driver.get("https://web.whatsapp.com")

# print("Please scan the QR code and open the chat you want to send messages to.")
# time.sleep(40)

# print("Click on the message input box within 10 seconds...")
time.sleep(15)

for i in range(times):
    try:
        pyautogui.typewrite(msg)
        pyautogui.press("enter")
        print(f"Sent message {i+1}")
        time.sleep(0.5)  
    except Exception as e:
        print(f"Error on message {i+1}: {e}")
        break

print("Done sending messages!")
