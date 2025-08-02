# 📝 FloatingNote

<div align="center">

![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%2011-brightgreen.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Dependencies](https://img.shields.io/badge/Dependencies-None-success.svg)

*A modern, borderless sticky note application that floats above all windows*

[Features](#-features) •
[Installation](#-installation) •
[Usage](#-usage) •
[Screenshots](#-screenshots) •
[Contributing](#-contributing)

</div>

---

## ✨ Features

### 🎨 **Modern Design**
- **Borderless Interface** - Clean, modern look without traditional window borders
- **Dark Theme** - Easy on the eyes with a sleek dark color scheme
- **Glass-style Title Bar** - Elegant window controls with hover effects
- **Responsive UI** - Adapts beautifully to different window sizes

### 🚀 **Core Functionality**
- **Always on Top** - Stays visible above all other applications
- **Resizable & Draggable** - Intuitive window management with custom resize corner
- **Auto-save** - Your notes are automatically preserved between sessions
- **Taskbar Integration** - Appears in Windows taskbar and Alt+Tab switcher

### 📚 **Smart History System**
- **JSON Database** - Lightweight local storage for all your notes
- **Search & Filter** - Quickly find notes with real-time search
- **One-click Save** - Floating save button for easy note archiving
- **Context Menu** - Right-click options for note management

### 🔧 **Technical Highlights**
- **Zero Dependencies** - Uses only Python's built-in `tkinter` library
- **Dual-window Architecture** - Clever solution for borderless windows with taskbar presence
- **Memory Efficient** - Proper cleanup and resource management
- **Cross-session Persistence** - Notes survive application restarts

---

## 🚀 Installation

### Prerequisites
- **Python 3.6+** (with tkinter - included in most Python installations)
- **Windows 11** (primary target, may work on Windows 10)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/floatingnote.git
   cd floatingnote
   ```

2. **Run the application**
   ```bash
   python sticky_notepad.py
   ```

3. **Or use the convenient launcher**
   ```bash
   start_sticky_note.bat
   ```

> 💡 **Tip**: The `.bat` file runs the app silently without showing a command prompt window

---

## 🎯 Usage

### Basic Operations
- **✍️ Writing**: Click in the text area and start typing
- **💾 Saving**: Click the disk icon (💾) in the bottom-left corner
- **🔍 Searching**: Switch to History tab and use the search bar
- **📋 Loading**: Double-click any note in the history list

### Window Controls
- **📌 Always on Top**: The note stays visible above other windows
- **📏 Resizing**: Drag the corner grip in the bottom-right
- **🖱️ Moving**: Drag the title bar to reposition
- **➖ Minimize**: Click the minimize button in the title bar
- **❌ Close**: Click the red X button

### History Management
- **🗑️ Clear All**: Click the trash icon to remove all saved notes
- **🔍 Search**: Type in the search box to filter notes
- **📝 Load Note**: Double-click to load a saved note
- **🗂️ Context Menu**: Right-click for additional options

---

## 📱 Screenshots

### Main Interface
```
┌─────────────────────────────────┐
│ ✨ Sticky Note          ➖ ❌   │
├─────────────────────────────────┤
│  📝 Note  │  📚 History        │
├─────────────────────────────────┤
│                                 │
│  Your notes go here...          │
│                                 │
│                                 │
│ 💾                           ⋮⋮ │
└─────────────────────────────────┘
```

### History Tab
```
┌─────────────────────────────────┐
│ ✨ Sticky Note          ➖ ❌   │
├─────────────────────────────────┤
│  📝 Note  │  📚 History        │
├─────────────────────────────────┤
│ 🔍 [Search notes...]      🗑️   │
├─────────────────────────────────┤
│ • Meeting notes - 2025-01-02    │
│ • Shopping list - 2025-01-01    │
│ • Project ideas - 2024-12-30    │
│                                 │
└─────────────────────────────────┘
```

---

## 🛠️ Technical Details

### Architecture
- **Dual Window System**: Hidden parent window for taskbar + borderless display window
- **Modern UI Components**: Custom styled ttk.Notebook with hover effects
- **JSON Storage**: Lightweight database with timestamp and preview fields
- **Event-driven**: Responsive to mouse and keyboard interactions

### File Structure
```
floatingnote/
├── sticky_notepad.py          # Main application
├── start_sticky_note.bat      # Silent launcher
├── sticky_notes_history.json  # Auto-generated data file
└── README.md                   # This file
```

### Data Format
```json
{
  "id": 1,
  "content": "Full note content...",
  "timestamp": "2025-01-02T10:30:00",
  "preview": "First 50 characters..."
}
```

---

## 🐛 Troubleshooting

### Common Issues

**Q: App doesn't appear in taskbar**
- Ensure you're running the latest version with dual-window architecture

**Q: Save button not visible**
- Look for the 💾 icon in the bottom-left corner of the Note tab

**Q: Scrollbar appears cut off**
- This has been fixed in recent versions - try restarting the app

**Q: Can't resize the window**
- Look for the grip pattern (⋮⋮) in the bottom-right corner

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **🍴 Fork** the repository
2. **🌿 Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **💾 Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **📤 Push** to the branch (`git push origin feature/amazing-feature`)
5. **🎯 Open** a Pull Request

### Development Guidelines
- Follow Python PEP 8 style guidelines
- Test on Windows 11 (primary target)
- Ensure no external dependencies beyond Python standard library
- Add comments for complex UI operations

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Built with Python's powerful `tkinter` library
- Inspired by the need for a clean, modern sticky note solution
- Thanks to the open-source community for continuous inspiration

---

<div align="center">

**⭐ Star this repo if you find it useful! ⭐**

Made with ❤️ and Python

</div>