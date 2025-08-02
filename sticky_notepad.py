import tkinter as tk
from tkinter import scrolledtext
import sys

class StickyNote:
    def __init__(self):
        self.root = None
        self.text_area = None
        try:
            self.root = tk.Tk()
            self.setup_window()
            self.create_ui()
        except Exception as e:
            print(f"Error initializing StickyNote: {e}")
            if self.root:
                self.root.destroy()
            sys.exit(1)
        
    def setup_window(self):
        if not self.root:
            return
            
        self.root.title("Sticky Note")
        self.root.geometry("300x200")
        self.root.minsize(200, 150)
        self.root.configure(bg='#2b2b2b')
        
        # Keep normal window for taskbar but style it minimal
        self.root.attributes('-topmost', True)
        
        # Ensure window is resizable
        self.root.resizable(True, True)
            
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)
        
    def create_ui(self):
        if not self.root:
            return
            
        try:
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
                selectforeground='white',
                undo=True,  # Enable undo/redo
                maxundo=20  # Limit undo stack to prevent memory issues
            )
            self.text_area.pack(fill='both', expand=True, padx=2, pady=2)
            
            # Focus on text area
            self.text_area.focus_set()
            
        except Exception as e:
            print(f"Error creating UI: {e}")
            self.quit_app()
        
    def quit_app(self):
        try:
            # Clear text area to free memory
            if self.text_area:
                self.text_area.delete('1.0', tk.END)
                self.text_area = None
                
            # Destroy window
            if self.root:
                self.root.quit()  # Exit mainloop
                self.root.destroy()  # Destroy window
                self.root = None
                
        except Exception as e:
            print(f"Error during cleanup: {e}")
        finally:
            sys.exit(0)
        
    def run(self):
        if not self.root:
            return
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.quit_app()
        except Exception as e:
            print(f"Error in mainloop: {e}")
            self.quit_app()

if __name__ == "__main__":
    app = StickyNote()
    app.run()