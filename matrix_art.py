import numpy as np
import os
import time
import msvcrt
import ctypes  # Interface for calling Windows system-level APIs
from ctypes import wintypes  # Explicitly import Windows types
from colorama import Fore, init

# Initialize colorama for colored terminal support
init(autoreset=True)


# --- Windows API Technical Definitions ---

# Define COORD structure manually because ctypes.wintypes might lack it
class COORD(ctypes.Structure):
     _fields_ = [("X", ctypes.c_short), ("Y", ctypes.c_short)]


STD_OUTPUT_HANDLE = -11
kernel32 = ctypes.windll.kernel32
user32 = ctypes.windll.user32


def set_hard_fullscreen():
     """
     Developer Intent:
     Force the console into a strict Fullscreen state and lock system styles
     to prevent the user from resizing or windowing the application.
     This creates an 'immersive' matrix environment.
     """
     # 1. Get standard output handle
     h_out = kernel32.GetStdHandle(STD_OUTPUT_HANDLE)

     # 2. Trigger Fullscreen mode (1 = Fullscreen)
     # Using the manually defined COORD class to prevent AttributeError
     kernel32.SetConsoleDisplayMode(h_out, 1, ctypes.byref(COORD(0, 0)))

     # 3. Get the Window Handle (HWND) and modify its style attributes
     hwnd = kernel32.GetConsoleWindow()

     # Retrieve current window styles (GWL_STYLE = -16)
     style = user32.GetWindowLongW(hwnd, -16)

     # Apply bitwise 'AND NOT' to remove Maximize button and Resizing frame
     # WS_MAXIMIZEBOX = 0x00010000 | WS_THICKFRAME = 0x00040000
     user32.SetWindowLongW(hwnd, -16, style & ~0x00010000 & ~0x00040000)


def clear_screen():
     """Wipes the console buffer using system commands to maintain performance."""
     os.system('cls' if os.name == 'nt' else 'clear')


def format_matrix(matrix):
     """
     Visual Logic:
     Renders the NumPy array wrapped in pipes '|'.
     This creates a technical 'data-stream' appearance preferred in JDM/Toku HUDs.
     """
     for row in matrix:
          row_str = " ".join(map(str, row))
          print(f"| {row_str} |")


def main():
     # Force fullscreen and lock resizing at the very beginning
     try:
          set_hard_fullscreen()
     except Exception as e:
          # Fallback if API call fails on non-Windows systems
          print(f"System UI Warning: {e}")

     # --- Configuration Phase ---
     clear_screen()
     print("=== J4N3 | MATRIX ART NUMPY ENGINE ===")
     print("Developer: Nguyen Viet Anh (VKU)")
     print("\nSelect your Matrix Density (Grid Size):")
     print(" [A] 16 x 16 (Standard Driver)")
     print(" [B] 24 x 24 (Rider System)")
     print(" [C] 32 x 32 (Super Ultra Chaos)")
     print("=======================================")

     # Keystroke capture for initial setup
     grid_size = 16
     while True:
          if msvcrt.kbhit():
               choice = msvcrt.getch().decode('utf-8').lower()
               if choice == 'a':
                    grid_size = 16; break
               elif choice == 'b':
                    grid_size = 24; break
               elif choice == 'c':
                    grid_size = 32; break

     running = True
     # Initialize matrix using NumPy's high-efficiency random generator
     current_matrix = np.random.randint(0, 10, (grid_size, grid_size))

     clear_screen()
     print(f"System Online: {grid_size}x{grid_size} Matrix Deployed.")
     print("Control Keys: [P] Pause/Resume | [Esc] Exit System")
     time.sleep(1.5)

     # --- Execution Loop ---
     while True:
          # Non-blocking input check to ensure the matrix never 'stutters'
          if msvcrt.kbhit():
               try:
                    raw_key = msvcrt.getch()

                    # Handling multi-byte 'Scan Codes' for arrows/F-keys to avoid Unicode errors
                    if raw_key in [b'\xe0', b'\x00']:
                         msvcrt.getch()  # Clear the buffer for the second byte
                         continue

                    key = raw_key.decode('utf-8').lower()
                    if key == 'p':
                         # Toggle execution state
                         running = not running
                    elif key == chr(27):  # ASCII 27 is the Escape key
                         break
               except:
                    # Silence any input-related decoding errors
                    continue

          clear_screen()

          if running:
               # Generate new data for every frame to simulate a live data stream
               current_matrix = np.random.randint(0, 10, (grid_size, grid_size))
               format_matrix(current_matrix)
               print(f"\n>>> STATUS: {grid_size}x{grid_size} RUNNING (P to pause) <<<")
          else:
               # Display last known matrix state (Freeze Frame effect)
               format_matrix(current_matrix)
               print(f"\n>>> STATUS: {grid_size}x{grid_size} STOPPED (P to resume) <<<")

          # Synchronization: 0.05s provides a smooth 20 FPS visual experience
          time.sleep(0.05)


if __name__ == '__main__':
     # Entry point safety check
     main()