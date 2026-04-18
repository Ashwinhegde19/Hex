import sys
import os
import queue
import time
import numpy as np
import sounddevice as sd
from pynput import keyboard
from faster_whisper import WhisperModel
import pyperclip
import pyautogui

# Configuration
MODEL_SIZE = "base.en" # Use "small" or "medium" for better accuracy
SAMPLE_RATE = 16000
CHANNELS = 1
HOTKEY = keyboard.Key.f8  # Press and hold F8

print(f"Loading Whisper model '{MODEL_SIZE}'...")
model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")
print("Model loaded.")

recording = False
audio_q = queue.Queue()
audio_data = []

def audio_callback(indata, frames, time_info, status):
    """This is called for each audio block by sounddevice."""
    if status:
        print(status, file=sys.stderr)
    if recording:
        audio_q.put(indata.copy())

def transcribe_and_paste(audio_array):
    print("Transcribing...")

    # faster-whisper expects 1D float32 array
    audio_flat = audio_array.flatten().astype(np.float32)

    if len(audio_flat) == 0:
        print("No audio data recorded.")
        return

    # Transcribe
    segments, info = model.transcribe(audio_flat, beam_size=5)
    text = "".join([segment.text for segment in segments]).strip()

    if text:
        print(f"Transcription: {text}")
        # Copy to clipboard
        pyperclip.copy(text)

        # Give a tiny bit of time for clipboard to sync
        time.sleep(0.1)

        # Paste using pyautogui
        # In Linux, ctrl+v usually pastes, but sometimes shift+insert is more reliable
        # depending on the terminal. We'll use ctrl+v as it's standard for GUI apps.
        pyautogui.hotkey('ctrl', 'v')
    else:
        print("No speech detected.")

def on_press(key):
    global recording, audio_data, audio_q
    if key == HOTKEY:
        if not recording:
            print("Recording started...")
            recording = True
            audio_data = []
            # clear the queue
            while not audio_q.empty():
                audio_q.get()

def on_release(key):
    global recording, audio_data
    if key == HOTKEY:
        if recording:
            recording = False
            print("Recording stopped.")

            # Drain the queue
            while not audio_q.empty():
                audio_data.append(audio_q.get())

            if audio_data:
                audio_array = np.concatenate(audio_data, axis=0)
                transcribe_and_paste(audio_array)

            audio_data = []

def main():
    print(f"Press and hold {HOTKEY} to record your voice. Release it to transcribe and paste.")
    print("Press Ctrl+C to exit.")

    # Start the continuous audio stream
    try:
        with sd.InputStream(samplerate=SAMPLE_RATE, channels=CHANNELS, dtype='float32', callback=audio_callback):
            # Start global keyboard listener
            with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
                listener.join()
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)

if __name__ == "__main__":
    main()
