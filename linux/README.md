# Hex for Linux

This is a Python-based port of [Hex](https://github.com/kitlangton/Hex) specifically designed for Linux users. It uses `faster-whisper` for fast local transcription, `sounddevice` for recording, and `pynput` for global hotkey listening.

## Prerequisites

On Linux, you will need to install a few system dependencies to allow recording audio, listening to global keystrokes, and pasting text.

For Debian/Ubuntu-based systems, run:

```bash
sudo apt-get update
sudo apt-get install python3-dev portaudio19-dev python3-tk xclip xdotool
```

- `portaudio19-dev`: Required for `sounddevice` to capture microphone input.
- `xclip`: Required for `pyperclip` to interact with the system clipboard.
- `xdotool` (optional but recommended): Useful if you want an alternative to `pyautogui` for pasting text in certain X11 environments.

**Note on Wayland:**
If you are running Wayland instead of X11, `pynput` (global hotkeys) and `pyautogui` (pasting) might have issues or require additional permissions/tools like `ydotool` and `wl-clipboard`. X11 is highly recommended for best compatibility.

## Installation

1. (Optional) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the script from your terminal:

```bash
python3 hex_linux.py
```

By default, the script binds to **F8**.
- **Press and hold** `F8` to start recording.
- **Release** `F8` to stop recording, transcribe via Whisper, and automatically paste the text into your currently focused window.

> The first time you run the script, it will download the Whisper `base.en` model (approx. ~140MB). Subsequent runs will be much faster.

## Customization

You can open `hex_linux.py` to change the configuration:
- `MODEL_SIZE`: Change to `"small"`, `"medium"`, or `"large-v3"` for better accuracy (requires more RAM/CPU).
- `HOTKEY`: Change from `keyboard.Key.f8` to another key (e.g., `keyboard.Key.f9`).
