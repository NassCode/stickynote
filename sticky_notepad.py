import tkinter as tk
from tkinter import scrolledtext

class StickyNote:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        self.create_ui()
        
    def setup_window(self):
        self.root.title("Sticky Note")
        self.root.geometry("300x200")
        self.root.minsize(200, 150)
        self.root.configure(bg='#2b2b2b')
        
        # Keep normal window for taskbar but style it minimal
        self.root.attributes('-topmost', True)
        
        # Hide window controls but keep taskbar presence
        try:
            # Remove maximize/minimize buttons, keep close
            self.root.resizable(True, True)
        except:
            pass
            
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)
        
    def create_ui(self):
        # Main text area (no custom title bar needed)
        self.text_area = scrolledtext.ScrolledText(
            self.root,
            wrap='word',
            bg='#3c3c3c',
            fg='white',
            font=('Consolas', 11),
            bd=0,
            padx=10,
            pady=10,
            insertbackground='#007acc',
            selectbackground='#007acc',
            selectforeground='white'
        )
        self.text_area.pack(fill='both', expand=True, padx=2, pady=2)
        
        # Focus on text area
        self.text_area.focus_set()
        
    def quit_app(self):
        self.root.destroy()
        
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = StickyNote()
    app.run()