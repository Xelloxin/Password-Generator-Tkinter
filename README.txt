# 🔐 Tkinter Password Generator & Manager

A lightweight, secure desktop application built using Python and Tkinter that generates strong, randomized passwords and safely logs your login credentials to a local text file.

---

## ✨ Features

*   **One-Click Generation**: Instantly builds highly secure passwords containing a randomized mix of letters (uppercase & lowercase), numbers, and special symbols.
*   **Auto-Copy to Clipboard**: Generated passwords are automatically copied to your clipboard via `pyperclip` for fast pasting.
*   **Input Validation**: Built-in error dialogue prevents saving blank inputs or incomplete fields.
*   **Visual Confirmation**: Displays an interactive pop-up dialogue showing your inputs so you can verify them before writing to disk.
*   **Local Storage**: Appends your structured logs safely into a local `passwords.txt` data file.

---

## 📸 Interface Layout

The graphical user interface follows a structured 3-column grid design:
*   **Logo Canvas**: Anchored at the top center.
*   **Website Field**: Automatically gains focus on app startup.
*   **Email Field**: Pre-filled with your default fallback username.
*   **Password Section**: Features a split configuration placing the character entry box right next to the dynamic **Generate Password** trigger button.

---

## 🛠️ Requirements & Dependencies

The project uses Python 3 and relies heavily on built-in standard frameworks along with one external module:

| Module | Type | Purpose |
| :--- | :--- | :--- |
| `tkinter` | Built-in | Manages widgets, event loops, and dialogue layouts. |
| `random` | Built-in | Executes pseudo-random list selection and array shuffling. |
| `pyperclip` | External | Provides cross-platform clipboard copy capabilities. |

---

## 🚀 Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/your-username/password-generator.git
    cd password-generator
    ```

2.  **Install External Dependencies**
    Install `pyperclip` using your terminal pipeline:
    ```bash
    pip install pyperclip
    ```

3.  **Asset Dependencies**
    Ensure your directory structure contains your custom branding image named exactly **`new_logo.png`** in the same root folder as the script:
    ```text
    ├── password_generator.py
    └── new_logo.png
    ```

4.  **Run the Application**
    Execute the core main loop:
    ```bash
    python password_generator.py
    ```

---

## 💾 Data Storage Format

When you click **Add**, data is cleanly appended to `passwords.txt` using pipe-delimiters for effortless parsing or manual inspection:

```text
Google | abcdfg@gmail.com | !kL9+aA7&m2O
GitHub | abcdfg@gmail.com | 8#xV(K2mP+p9
```
