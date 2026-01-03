# PyPods Tray 🎧

**A simple System Tray app to monitor your AirPods on Windows.**

I love my AirPods, but using them on Windows is kinda annoying because I never know how much battery is left. So I wrote this little Python script to put an icon in the taskbar.

## 🚀 Features
- Runs in the system tray (background).
- Scans for BLE (Bluetooth Low Energy) devices.
- Shows a battery indicator (Work in Progress).

## 🛠️ How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the script:
   ```bash
   python src/main.py
   ```

## 📝 Note
This is a junior-level project I made to learn about `asyncio` and Windows APIs. Reading Apple's proprietary battery data is tricky, so this version is an experimental MVP!

## 🤝 Contributing
Feel free to open a PR if you know how to decode the battery UUIDs!
