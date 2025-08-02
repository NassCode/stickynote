import tkinter as tk
from tkinter import scrolledtext, ttk, messagebox
import sys
import json
import os
from datetime import datetime

class StickyNote:
    def __init__(self):
        self.parent_window = None
        self.main_window = None
        self.text_area = None
        self.title_bar = None
        self.resize_corner = None
        self.notebook = None
        self.history_frame = None
        self.history_listbox = None
        self.search_var = None
        self.history_file = "sticky_notes_history.json"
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
        self.main_window.geometry("350x280")
        self.main_window.minsize(300, 220)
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
            
            # Create notebook for tabs
            self.notebook = ttk.Notebook(self.main_window)
            self.notebook.pack(fill='both', expand=True, padx=3, pady=(0,3))
            
            # Note tab
            note_frame = tk.Frame(self.notebook, bg='#3c3c3c')
            self.notebook.add(note_frame, text='📝 Note')
            
            # Main text area
            self.text_area = scrolledtext.ScrolledText(
                note_frame,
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
            self.text_area.pack(fill='both', expand=True, padx=8, pady=8)
            
            # Small save icon button positioned at top-left corner
            save_btn = tk.Button(
                note_frame,
                text='💾',
                bg='#007acc',
                fg='white',
                font=('Segoe UI', 12),
                bd=1,
                relief='raised',
                width=2,
                height=1,
                command=self.save_current_note
            )
            save_btn.place(x=10, rely=1.0, y=-30, anchor='sw')
            self._add_hover_effect(save_btn, '#007acc', '#005a9e')
            
            # History tab
            self.create_history_tab()
            
            # Create resize corner (positioned relative to main window, not overlapping content)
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
    
    def show_toast(self, message):
        """Show a temporary toast notification"""
        if not self.main_window:
            return
            
        toast = tk.Label(
            self.main_window,
            text=message,
            bg='#2d5016',
            fg='white',
            font=('Segoe UI', 9),
            padx=12,
            pady=6,
            relief='solid',
            bd=1
        )
        toast.place(relx=0.5, y=50, anchor='n')
        
        # Auto-hide after 2 seconds
        self.main_window.after(2000, lambda: toast.destroy() if toast.winfo_exists() else None)
    
    def load_history(self):
        """Load history from JSON file"""
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            return []
        except Exception as e:
            print(f"Error loading history: {e}")
            return []
    
    def save_history(self, history):
        """Save history to JSON file"""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(history, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving history: {e}")
    
    def add_to_history(self, content):
        """Add a note to history"""
        if not content.strip():
            return
            
        history = self.load_history()
        
        # Create new entry
        entry = {
            'id': len(history) + 1,
            'content': content.strip(),
            'timestamp': datetime.now().isoformat(),
            'preview': content.strip()[:50] + ('...' if len(content.strip()) > 50 else '')
        }
        
        # Add to beginning of list (newest first)
        history.insert(0, entry)
        
        # Keep only last 100 entries to prevent file bloat
        history = history[:100]
        
        self.save_history(history)
        self.refresh_history_list()
    
    def delete_history_entry(self, entry_id):
        """Delete a specific history entry"""
        history = self.load_history()
        history = [entry for entry in history if entry.get('id') != entry_id]
        self.save_history(history)
        self.refresh_history_list()
    
    def clear_all_history(self):
        """Clear all history entries"""
        if messagebox.askyesno("Clear History", "Are you sure you want to clear all history?"):
            self.save_history([])
            self.refresh_history_list()
    
    def create_history_tab(self):
        """Create the history tab UI"""
        self.history_frame = tk.Frame(self.notebook, bg='#3c3c3c')
        self.notebook.add(self.history_frame, text='📚 History')
        
        # Search frame
        search_frame = tk.Frame(self.history_frame, bg='#3c3c3c')
        search_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(search_frame, text='🔍', bg='#3c3c3c', fg='white', font=('Segoe UI', 10)).pack(side='left')
        
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            bg='#2b2b2b',
            fg='white',
            font=('Segoe UI', 9),
            bd=1,
            relief='solid'
        )
        search_entry.pack(side='left', fill='x', expand=True, padx=(5,10))
        search_entry.bind('<KeyRelease>', self.on_search)
        
        # Clear history button
        clear_btn = tk.Button(
            search_frame,
            text='🗑️ Clear',
            bg='#e74c3c',
            fg='white',
            font=('Segoe UI', 8),
            bd=0,
            padx=8,
            pady=2,
            command=self.clear_all_history
        )
        clear_btn.pack(side='right')
        self._add_hover_effect(clear_btn, '#e74c3c', '#c0392b')
        
        # History listbox with scrollbar
        list_frame = tk.Frame(self.history_frame, bg='#3c3c3c')
        list_frame.pack(fill='both', expand=True, padx=10, pady=(0,10))
        
        # Scrollbar
        scrollbar = tk.Scrollbar(list_frame, bg='#404040')
        scrollbar.pack(side='right', fill='y')
        
        # Listbox
        self.history_listbox = tk.Listbox(
            list_frame,
            bg='#2b2b2b',
            fg='white',
            font=('Segoe UI', 9),
            bd=0,
            selectbackground='#007acc',
            selectforeground='white',
            yscrollcommand=scrollbar.set
        )
        self.history_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self.history_listbox.yview)
        
        # Bind events
        self.history_listbox.bind('<Double-Button-1>', self.load_history_item)
        self.history_listbox.bind('<Button-3>', self.show_history_context_menu)
        
        # Load initial history
        self.refresh_history_list()
    
    def save_current_note(self):
        """Save current note content to history"""
        content = self.text_area.get('1.0', tk.END)
        self.add_to_history(content)
        self.show_toast("Saved ✓")
    
    def on_search(self, event=None):
        """Filter history based on search term"""
        self.refresh_history_list()
    
    def refresh_history_list(self):
        """Refresh the history listbox with current data"""
        if not self.history_listbox:
            return
            
        # Clear current list
        self.history_listbox.delete(0, tk.END)
        
        # Load history
        history = self.load_history()
        search_term = self.search_var.get().lower() if self.search_var else ""
        
        # Filter and display
        for entry in history:
            if not search_term or search_term in entry.get('content', '').lower():
                # Format display text
                timestamp = datetime.fromisoformat(entry['timestamp']).strftime('%m/%d %H:%M')
                display_text = f"[{timestamp}] {entry['preview']}"
                self.history_listbox.insert(tk.END, display_text)
                
                # Store entry ID for reference
                self.history_listbox.insert(tk.END, f"__ID__{entry['id']}")
                self.history_listbox.delete(tk.END)  # Remove the ID line but keep reference
                
    def load_history_item(self, event=None):
        """Load selected history item into text area"""
        selection = self.history_listbox.curselection()
        if not selection:
            return
            
        index = selection[0]
        history = self.load_history()
        search_term = self.search_var.get().lower() if self.search_var else ""
        
        # Get filtered history
        filtered_history = [entry for entry in history 
                          if not search_term or search_term in entry.get('content', '').lower()]
        
        if index < len(filtered_history):
            entry = filtered_history[index]
            self.text_area.delete('1.0', tk.END)
            self.text_area.insert('1.0', entry['content'])
            
            # Switch to note tab
            self.notebook.select(0)
    
    def show_history_context_menu(self, event):
        """Show context menu for history items"""
        selection = self.history_listbox.curselection()
        if not selection:
            return
            
        # Create context menu
        context_menu = tk.Menu(self.main_window, tearoff=0, bg='#2b2b2b', fg='white')
        context_menu.add_command(label="Load", command=self.load_history_item)
        context_menu.add_command(label="Delete", command=lambda: self.delete_selected_history())
        
        try:
            context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            context_menu.grab_release()
    
    def delete_selected_history(self):
        """Delete the selected history entry"""
        selection = self.history_listbox.curselection()
        if not selection:
            return
            
        index = selection[0]
        history = self.load_history()
        search_term = self.search_var.get().lower() if self.search_var else ""
        
        # Get filtered history
        filtered_history = [entry for entry in history 
                          if not search_term or search_term in entry.get('content', '').lower()]
        
        if index < len(filtered_history):
            entry = filtered_history[index]
            if messagebox.askyesno("Delete Entry", "Are you sure you want to delete this entry?"):
                self.delete_history_entry(entry['id'])
    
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
            self.notebook = None
            self.history_frame = None
            self.history_listbox = None
            self.search_var = None
            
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