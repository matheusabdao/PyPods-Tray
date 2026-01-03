import asyncio
import threading
from PIL import Image, ImageDraw
import pystray
from bleak import BleakScanner

# Global variable to store battery level (simulated for now if device not found)
battery_level = "Unknown"

def create_image(level):
    """Creates a tray icon with the battery percentage."""
    width = 64
    height = 64
    color1 = "black"
    color2 = "white"

    image = Image.new('RGB', (width, height), color1)
    dc = ImageDraw.Draw(image)
    
    # Draw a simple battery shape
    dc.rectangle((10, 20, 50, 44), fill=color1, outline=color2, width=3)
    dc.rectangle((50, 26, 54, 38), fill=color2)
    
    # Fill based on level
    if level != "Unknown" and isinstance(level, int):
        fill_width = 10 + (40 * (level / 100))
        fill_color = "green" if level > 20 else "red"
        dc.rectangle((12, 22, fill_width, 42), fill=fill_color)
    
    return image

async def scan_devices():
    """Scans for BLE devices."""
    global battery_level
    print("Scanning for devices...")
    devices = await BleakScanner.discover()
    for d in devices:
        # Simple filter for Apple devices or Headphones
        if d.name and ("AirPods" in d.name or "Headphone" in d.name):
            print(f"Found: {d.name}")
            # Note: Reading real battery from AirPods on Windows requires 
            # connecting and reading specific UUIDs which is complex.
            # This is a placeholder for the logic.
            battery_level = 85 # Simulated for demo
            icon.title = f"{d.name}: {battery_level}%"

def update_status(icon):
    """Background loop to update status."""
    asyncio.run(scan_devices())

def setup(icon):
    icon.visible = True
    # Run scan in a separate thread to not block UI
    threading.Thread(target=update_status, args=(icon,), daemon=True).start()

def on_exit(icon, item):
    icon.stop()

# Tray Menu
menu = (pystray.MenuItem('Rescan', update_status), pystray.MenuItem('Exit', on_exit))
icon = pystray.Icon("name", create_image(50), "PyPods: Searching...", menu)

if __name__ == "__main__":
    print("Starting PyPods Tray...")
    icon.run(setup)
