
import tkinter as tk
import functions


# Create the main window
window = tk.Tk()
window.title("SSHAnalyzer")
window.geometry("1300x850") # Width and height of the window


# Create the terminal display
terminal = tk.Text(window, bg="black", fg="white")
terminal.config(font=("Courier", 12))
terminal.pack(fill="both", expand=True)  # Fills the available space


# ASCII art for the title
# The r allows us to use backslashes without causing issues
banner = r"""
  ____ ____  _   _    _    _   _    _    _  __   _________ ____
 / ___/ ___|| | | |  / \  | \ | |  / \  | | \ \ / /__  / |  _ \
 \___ \___ \| |_| | / _ \ |  \| | / _ \ | |  \ V /  / /  | |_) |
  ___) |__) |  _  |/ ___ \| |\  |/ ___ \| |___| |  / /_  |  _ <
 |____/____/|_| |_/_/   \_\_| \_/_/   \_\_____|_| /____| |_| \_\

                 SSH Threat Detector
---------------------------------------------------------------
"""


# Menu options for the user
menu = """
0) Exit
1) Select SSH Log
2) Analyze Log
3) Save Result
4) View History
5) View Statistics
6) View Banned IPs

Enter an option: """


# Display the title and menu
terminal.insert(tk.END, banner)
terminal.insert(tk.END, menu)

# Allow the user to type directly inside the terminal
terminal.config(insertbackground="white")  # White typing cursor
terminal.focus()


# Keep the window running
window.mainloop()
