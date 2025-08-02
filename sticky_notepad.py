import tkinter as tk
from tkinter import scrolledtext
import sys

class StickyNotepad:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        self.create_widgets()
        
    def setup_window(self):
        # Set window properties
        self.root.title("Sticky Notepad")
        self.root.geometry("300x200")
        self.root.minsize(200, 150)
        
        # Make window always stay on top
        self.root.attributes('-topmost', True)
        
        # Configure window behavior
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def create_widgets(self):
        # Create main frame
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create text area with scrollbar
        self.text_area = scrolledtext.ScrolledText(
            main_frame,
            wrap=tk.WORD,
            font=("Arial", 10),
            bg="#FFFACD",  # Light yellow background
            fg="black"
        )
        self.text_area.pack(fill=tk.BOTH, expand=True)
        
        # Create button frame
        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(5, 0))
        
        # Minimize button
        minimize_btn = tk.Button(
            button_frame,
            text="—",
            command=self.minimize_window,
            width=3,
            font=("Arial", 8, "bold")
        )
        minimize_btn.pack(side=tk.LEFT)
        
        # Clear button
        clear_btn = tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_text,
            font=("Arial", 8)
        )
        clear_btn.pack(side=tk.RIGHT)
        
    def minimize_window(self):
        """Minimize the window"""
        self.root.iconify()
        
    def clear_text(self):
        """Clear all text from the notepad"""
        self.text_area.delete(1.0, tk.END)
        
    def on_closing(self):
        """Handle window closing"""
        self.root.destroy()
        sys.exit()
        
    def run(self):
        """Start the application"""
        self.root.mainloop()

if __name__ == "__main__":
    app = StickyNotepad()
    app.run()