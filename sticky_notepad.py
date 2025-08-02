import tkinter as tk
from tkinter import scrolledtext
import sys

class StickyNote:
    def __init__(self):
        self.parent_window = None
        self.main_window = None
        self.text_area = None
        self.title_bar = None
        self.resize_corner = None
        self.drag_start_x = 0
        self.drag_start_y = 0
        self.is_minimized = False
        self.resize_start_x = 0
        self.resize_start_y = 0
        self.resize_start_width = 0
        self.resize_start_height = 0
        
        try:
            self.create_windows()
            self.setup_windows()
            self.create_ui()
        except Exception as e:
            print(f"Error initializing StickyNote: {e}")
            self.cleanup()
            sys.exit(1)
    
    def create_windows(self):
        # Create hidden parent window for taskbar presence
        self.parent_window = tk.Tk()
        self.parent_window.title("Sticky Note")
        self.parent_window.geometry("1x1+0+0")  # Tiny size
        self.parent_window.withdraw()  # Hide it
        
        # Create borderless child window for actual display
        self.main_window = tk.Toplevel(self.parent_window)
        
    def setup_windows(self):
        # Setup parent window (for taskbar)
        self.parent_window.protocol("WM_DELETE_WINDOW", self.quit_app)
        self.parent_window.bind("<FocusIn>", self.restore_from_taskbar)
        
        # Setup main window (borderless display)
        self.main_window.title("Sticky Note Display")
        self.main_window.geometry("300x230")
        self.main_window.minsize(250, 180)
        self.main_window.configure(bg='#2b2b2b')
        self.main_window.overrideredirect(True)
        self.main_window.attributes('-topmost', True)
        self.main_window.protocol("WM_DELETE_WINDOW", self.quit_app)
        
        # Show parent in taskbar
        self.parent_window.deiconify()
        self.parent_window.withdraw()  # Hide again but keep in taskbar
        
    def create_ui(self):
        if not self.main_window:
            return
            
        try:
            # Custom dark title bar
            self.title_bar = tk.Frame(self.main_window, bg='#1e1e1e', height=32)
            self.title_bar.pack(fill='x')
            self.title_bar.pack_propagate(False)
            
            # Title text
            title_label = tk.Label(
                self.title_bar,
                text="📝 Sticky Note",
                bg='#1e1e1e',
                fg='#ffffff',
                font=('Segoe UI', 9, 'bold'),
                anchor='w'
            )
            title_label.pack(side='left', padx=10, pady=8)
            
            # Window control buttons
            btn_frame = tk.Frame(self.title_bar, bg='#1e1e1e')
            btn_frame.pack(side='right', padx=5, pady=6)
            
            # Minimize button
            min_btn = tk.Button(
                btn_frame,
                text='−',
                bg='#404040',
                fg='white',
                font=('Segoe UI', 9, 'bold'),
                bd=0,
                width=3,
                height=1,
                command=self.minimize_window
            )
            min_btn.pack(side='left', padx=1)
            
            # Close button
            close_btn = tk.Button(
                btn_frame,
                text='✕',
                bg='#e74c3c',
                fg='white',
                font=('Segoe UI', 9, 'bold'),
                bd=0,
                width=3,
                height=1,
                command=self.quit_app
            )
            close_btn.pack(side='left', padx=(2,0))
            
            # Add hover effects
            self._add_hover_effect(min_btn, '#404040', '#505050')
            self._add_hover_effect(close_btn, '#e74c3c', '#c0392b')
            
            # Bind dragging to title bar
            self.title_bar.bind('<Button-1>', self.start_drag)
            self.title_bar.bind('<B1-Motion>', self.on_drag)
            title_label.bind('<Button-1>', self.start_drag)
            title_label.bind('<B1-Motion>', self.on_drag)
            
            # Main text area
            self.text_area = scrolledtext.ScrolledText(
                self.main_window,
                wrap='word',
                bg='#3c3c3c',
                fg='white',
                font=('Consolas', 11),
                bd=0,
                padx=12,
                pady=12,
                insertbackground='#007acc',
                selectbackground='#007acc',
                selectforeground='white',
                undo=True,
                maxundo=20
            )
            self.text_area.pack(fill='both', expand=True, padx=3, pady=(0,3))
            
            # Create resize corner
            self.resize_corner = tk.Frame(
                self.main_window,
                bg='#404040',
                width=15,
                height=15,
                cursor='size_nw_se'
            )
            self.resize_corner.place(relx=1.0, rely=1.0, anchor='se', x=-3, y=-3)
            
            # Bind resize events
            self.resize_corner.bind('<Button-1>', self.start_resize)
            self.resize_corner.bind('<B1-Motion>', self.on_resize)
            
            # Focus on text area
            self.text_area.focus_set()
            
        except Exception as e:
            print(f"Error creating UI: {e}")
            self.quit_app()
    
    def _add_hover_effect(self, button, normal_color, hover_color):
        """Add hover effect to button"""
        button.bind('<Enter>', lambda e: button.config(bg=hover_color))
        button.bind('<Leave>', lambda e: button.config(bg=normal_color))
    
    def start_drag(self, event):
        """Start dragging the window"""
        self.drag_start_x = event.x_root
        self.drag_start_y = event.y_root
    
    def on_drag(self, event):
        """Handle window dragging"""
        if not self.main_window:
            return
        try:
            x = self.main_window.winfo_x() + (event.x_root - self.drag_start_x)
            y = self.main_window.winfo_y() + (event.y_root - self.drag_start_y)
            self.main_window.geometry(f'+{x}+{y}')
            self.drag_start_x = event.x_root
            self.drag_start_y = event.y_root
        except tk.TclError:
            # Window may have been destroyed
            pass
    
    def start_resize(self, event):
        """Start resizing the window"""
        self.resize_start_x = event.x_root
        self.resize_start_y = event.y_root
        self.resize_start_width = self.main_window.winfo_width()
        self.resize_start_height = self.main_window.winfo_height()
    
    def on_resize(self, event):
        """Handle window resizing"""
        if not self.main_window:
            return
        try:
            # Calculate new size
            width_change = event.x_root - self.resize_start_x
            height_change = event.y_root - self.resize_start_y
            
            new_width = max(250, self.resize_start_width + width_change)  # Min width 250
            new_height = max(180, self.resize_start_height + height_change)  # Min height 180
            
            # Apply new size
            self.main_window.geometry(f'{new_width}x{new_height}')
        except tk.TclError:
            # Window may have been destroyed
            pass
    
    def minimize_window(self):
        """Minimize to taskbar"""
        if self.main_window and self.parent_window:
            try:
                self.is_minimized = True
                self.main_window.withdraw()
                self.parent_window.iconify()
            except tk.TclError:
                # Window may have been destroyed
                pass
    
    def restore_from_taskbar(self, event=None):
        """Restore window from taskbar"""
        if self.is_minimized and self.main_window and self.parent_window:
            try:
                self.is_minimized = False
                self.parent_window.deiconify()
                self.parent_window.withdraw()  # Hide parent again
                self.main_window.deiconify()
                self.main_window.lift()
                self.main_window.focus_force()
            except tk.TclError:
                # Window may have been destroyed
                pass
    
    def cleanup(self):
        """Clean up resources"""
        try:
            # Clear text area content and references
            if self.text_area:
                try:
                    self.text_area.delete('1.0', tk.END)
                except tk.TclError:
                    pass
                self.text_area = None
            
            # Clear UI element references
            self.title_bar = None
            self.resize_corner = None
            
            # Destroy windows in order
            if self.main_window:
                try:
                    self.main_window.destroy()
                except tk.TclError:
                    pass
                self.main_window = None
                
            if self.parent_window:
                try:
                    self.parent_window.quit()  # Exit mainloop first
                    self.parent_window.destroy()
                except tk.TclError:
                    pass
                self.parent_window = None
                
        except Exception as e:
            print(f"Error during cleanup: {e}")
    
    def quit_app(self):
        self.cleanup()
        sys.exit(0)
        
    def run(self):
        if not self.parent_window:
            return
        try:
            self.parent_window.mainloop()
        except KeyboardInterrupt:
            self.quit_app()
        except Exception as e:
            print(f"Error in mainloop: {e}")
            self.quit_app()

if __name__ == "__main__":
    app = StickyNote()
    app.run()