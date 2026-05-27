import argparse
import sys
import tkinter as tk
from tkinter import font as tkfont

# Import winsound safely for Windows OS notifications
try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False

# Color palette (Catppuccin Mocha inspired for a premium dark theme)
BG_COLOR = "#1e1e2e"          # Main background
SURFACE_COLOR = "#313244"     # Panel background
TEXT_MAIN = "#cdd6f4"         # White/grey text
TEXT_MUTED = "#a6adc8"        # Muted text
ACCENT_BLUE = "#89b4fa"       # Blue highlights
ACCENT_GREEN = "#a6e3a1"      # Green for active/success
ACCENT_RED = "#f38ba8"        # Red for alert/error
ACCENT_YELLOW = "#f9e2af"     # Yellow warnings

class EyeCareApp:
    def __init__(self, root, args):
        self.root = root
        self.root.title("20-20-20 Eye Care")
        self.root.geometry("400x280")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)
        
        # Configure intervals based on mode
        if args.test:
            self.work_duration = 10     # 10 seconds in test mode
            self.break_duration = 5     # 5 seconds in test mode
            print("[EyeCareApp] Started in TEST mode (10s work, 5s break).")
        else:
            self.work_duration = 20 * 60  # 20 minutes (1200 seconds)
            self.break_duration = 20      # 20 seconds
            print("[EyeCareApp] Started in normal mode (20m work, 20s break).")

        self.silent = args.silent
        self.time_left = self.work_duration
        self.is_running = True
        self.break_window = None

        # Setup custom fonts
        self.title_font = tkfont.Font(family="Segoe UI", size=18, weight="bold")
        self.large_font = tkfont.Font(family="Segoe UI", size=28, weight="bold")
        self.normal_font = tkfont.Font(family="Segoe UI", size=11, weight="normal")
        self.bold_font = tkfont.Font(family="Segoe UI", size=11, weight="bold")
        self.timer_font = tkfont.Font(family="Consolas", size=32, weight="bold")

        # Initialize UI Components
        self.create_widgets()
        
        # Start the timer loop
        self.update_timer()

    def play_sound(self, sound_type="start"):
        if self.silent or not HAS_WINSOUND:
            return
        
        try:
            if sound_type == "start":
                # Pleasant notification chime
                winsound.PlaySound("SystemNotification", winsound.SND_ALIAS | winsound.SND_ASYNC)
            elif sound_type == "end":
                # Success/completion chime
                winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS | winsound.SND_ASYNC)
        except Exception as e:
            # Fallback to a simple beep if system sounds fail
            try:
                winsound.Beep(880 if sound_type == "start" else 1000, 300)
            except Exception:
                pass

    def create_widgets(self):
        # Top Title banner
        title_label = tk.Label(
            self.root, 
            text="20-20-20 Eye Care", 
            font=self.title_font, 
            bg=BG_COLOR, 
            fg=ACCENT_BLUE
        )
        title_label.pack(pady=(20, 5))

        subtitle_label = tk.Label(
            self.root, 
            text="Protecting your eyes, one break at a time.", 
            font=self.normal_font, 
            bg=BG_COLOR, 
            fg=TEXT_MUTED
        )
        subtitle_label.pack(pady=(0, 15))

        # Main display box for status and timer
        self.display_panel = tk.Frame(self.root, bg=SURFACE_COLOR, bd=0, padx=20, pady=15)
        self.display_panel.pack(fill=tk.BOTH, expand=True, padx=20, pady=5)

        self.status_label = tk.Label(
            self.display_panel, 
            text="Timer Active", 
            font=self.bold_font, 
            bg=SURFACE_COLOR, 
            fg=ACCENT_GREEN
        )
        self.status_label.pack()

        self.countdown_label = tk.Label(
            self.display_panel, 
            text=self.format_time(self.time_left), 
            font=self.timer_font, 
            bg=SURFACE_COLOR, 
            fg=TEXT_MAIN
        )
        self.countdown_label.pack(pady=(5, 5))

        # Control Buttons
        self.btn_frame = tk.Frame(self.root, bg=BG_COLOR)
        self.btn_frame.pack(pady=(15, 20))

        self.toggle_btn = tk.Button(
            self.btn_frame, 
            text="Pause", 
            command=self.toggle_timer,
            font=self.bold_font,
            bg=SURFACE_COLOR,
            fg=TEXT_MAIN,
            activebackground=BG_COLOR,
            activeforeground=ACCENT_BLUE,
            bd=0,
            padx=20,
            pady=6,
            cursor="hand2"
        )
        self.toggle_btn.pack(side=tk.LEFT, padx=10)

        # Style bindings for buttons to create a smooth interactive hover effect
        self.toggle_btn.bind("<Enter>", lambda e: self.toggle_btn.configure(bg="#45475a"))
        self.toggle_btn.bind("<Leave>", lambda e: self.toggle_btn.configure(bg=SURFACE_COLOR))

        self.skip_btn = tk.Button(
            self.btn_frame, 
            text="Skip to Break", 
            command=self.trigger_break_now,
            font=self.bold_font,
            bg=SURFACE_COLOR,
            fg=ACCENT_YELLOW,
            activebackground=BG_COLOR,
            activeforeground=ACCENT_YELLOW,
            bd=0,
            padx=15,
            pady=6,
            cursor="hand2"
        )
        self.skip_btn.pack(side=tk.LEFT, padx=10)
        self.skip_btn.bind("<Enter>", lambda e: self.skip_btn.configure(bg="#45475a"))
        self.skip_btn.bind("<Leave>", lambda e: self.skip_btn.configure(bg=SURFACE_COLOR))

    def format_time(self, seconds):
        mins, secs = divmod(seconds, 60)
        return f"{mins:02d}:{secs:02d}"

    def toggle_timer(self):
        if self.is_running:
            self.is_running = False
            self.toggle_btn.configure(text="Resume", fg=ACCENT_GREEN)
            self.status_label.configure(text="Timer Paused", fg=ACCENT_RED)
        else:
            self.is_running = True
            self.toggle_btn.configure(text="Pause", fg=TEXT_MAIN)
            self.status_label.configure(text="Timer Active", fg=ACCENT_GREEN)

    def trigger_break_now(self):
        self.time_left = 0
        # Force tick immediately to pop open the window
        self.root.after(0, self.tick)

    def update_timer(self):
        self.root.after(1000, self.tick)

    def tick(self):
        if not self.is_running or self.break_window is not None:
            # If paused or already showing break, do not advance countdown
            self.root.after(1000, self.tick)
            return

        if self.time_left > 0:
            self.time_left -= 1
            self.countdown_label.configure(text=self.format_time(self.time_left))
            self.root.after(1000, self.tick)
        else:
            # Time is up! Start the break
            self.start_break()

    def start_break(self):
        self.play_sound("start")
        
        # Create full screen or large centered modal for reminder
        self.break_window = tk.Toplevel(self.root)
        self.break_window.title("Eye Care Break")
        self.break_window.configure(bg="#11111b")  # Darker contrast background
        
        # Set geometry & center it on screen
        win_w, win_h = 550, 360
        screen_w = self.break_window.winfo_screenwidth()
        screen_h = self.break_window.winfo_screenheight()
        pos_x = (screen_w - win_w) // 2
        pos_y = (screen_h - win_h) // 2
        self.break_window.geometry(f"{win_w}x{win_h}+{pos_x}+{pos_y}")
        
        # Keep window on top and capture focus
        self.break_window.attributes("-topmost", True)
        self.break_window.grab_set()
        
        # Prevent window from being resized
        self.break_window.resizable(False, False)

        # Handle window closure manually so they don't bypass easily
        self.break_window.protocol("WM_DELETE_WINDOW", self.skip_break)

        # Break title and messages
        title_lbl = tk.Label(
            self.break_window,
            text="LOOK AWAY!",
            font=tkfont.Font(family="Segoe UI", size=24, weight="bold"),
            bg="#11111b",
            fg=ACCENT_RED
        )
        title_lbl.pack(pady=(40, 10))

        desc_lbl = tk.Label(
            self.break_window,
            text="Look at an object at least 20 feet away\nand give your eyes a rest.",
            font=self.normal_font,
            bg="#11111b",
            fg=TEXT_MAIN,
            justify=tk.CENTER
        )
        desc_lbl.pack(pady=(5, 20))

        # Big Countdown Timer
        self.break_time_left = self.break_duration
        self.break_timer_label = tk.Label(
            self.break_window,
            text=str(self.break_time_left),
            font=tkfont.Font(family="Consolas", size=64, weight="bold"),
            bg="#11111b",
            fg=ACCENT_GREEN
        )
        self.break_timer_label.pack(pady=10)

        # Skip/Dismiss button
        skip_btn = tk.Button(
            self.break_window,
            text="Skip Break",
            command=self.skip_break,
            font=self.bold_font,
            bg=SURFACE_COLOR,
            fg=TEXT_MUTED,
            activebackground="#45475a",
            activeforeground=TEXT_MAIN,
            bd=0,
            padx=15,
            pady=6,
            cursor="hand2"
        )
        skip_btn.pack(pady=(20, 10))
        skip_btn.bind("<Enter>", lambda e: skip_btn.configure(bg="#45475a", fg=TEXT_MAIN))
        skip_btn.bind("<Leave>", lambda e: skip_btn.configure(bg=SURFACE_COLOR, fg=TEXT_MUTED))

        # Start countdown
        self.update_break_timer()

    def update_break_timer(self):
        if self.break_window is None:
            return

        if self.break_time_left > 0:
            self.break_time_left -= 1
            self.break_timer_label.configure(text=str(self.break_time_left))
            self.break_window.after(1000, self.update_break_timer)
        else:
            self.end_break()

    def end_break(self):
        self.play_sound("end")
        self.cleanup_break_window()
        # Reset and restart regular timer
        self.time_left = self.work_duration
        self.countdown_label.configure(text=self.format_time(self.time_left))
        # Resume listening
        self.update_timer()

    def skip_break(self):
        self.cleanup_break_window()
        # Reset and restart regular timer
        self.time_left = self.work_duration
        self.countdown_label.configure(text=self.format_time(self.time_left))
        self.update_timer()

    def cleanup_break_window(self):
        if self.break_window:
            self.break_window.grab_release()
            self.break_window.destroy()
            self.break_window = None

def main():
    parser = argparse.ArgumentParser(description="20-20-20 Eye Care Reminder App")
    parser.add_argument(
        "--test", "-t", 
        action="store_true", 
        help="Run in test mode (10s work, 5s break) to verify notification behavior."
    )
    parser.add_argument(
        "--silent", "-s", 
        action="store_true", 
        help="Mute audio reminder sounds."
    )
    args = parser.parse_args()

    root = tk.Tk()
    
    # Set app icon if available, or title bar styling
    try:
        # Use built-in system icon for a cleaner look
        root.iconbitmap(default=None)
    except Exception:
        pass

    app = EyeCareApp(root, args)
    
    # Close gracefully on exit
    def on_closing():
        app.cleanup_break_window()
        root.destroy()
        sys.exit(0)

    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
