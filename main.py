
import tkinter as tk
import functions
from data import banned_ips


#for option 1, do not touch
current_menu = "main"
selected_log = None
threat_level = None




# Create the main window
window = tk.Tk()
window.title("SSHAnalyzer")
window.geometry("800x500") # Width and height of the window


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

# Tkinter keeps a final newline. "end-1c" is the position just before it.
terminal.mark_set("input_start", "end-1c")
# Keep the mark to the left of any text typed at that spot.
terminal.mark_gravity("input_start", tk.LEFT)


def protect_output(event):
    # "insert" is the typing cursor. Move it back to the prompt if it's in old output.
    if terminal.compare("insert", "<", "input_start"):
        terminal.mark_set("insert", "end-1c")
        # "break" tells Tkinter to skip its usual action for this key.
        return "break"

    # At the start of the input, Backspace would erase part of the prompt.
    if event.keysym == "BackSpace" and terminal.compare("insert", "==", "input_start"):
        return "break"


terminal.bind("<KeyPress>", protect_output)


# Process the option when the user presses Enter
def handle_input(event):
    # Update the same menu, log, and threat level each time Enter is pressed.
    global current_menu, selected_log, threat_level

    # Read the text after the prompt and trim spaces from both ends.
    option = terminal.get("input_start", "end-1c").strip()

    # Check which option was selected
    if current_menu == "logs":
        if option.lower() in ("0", "exit"):
            current_menu = "main"
        elif option.isdecimal():
            # Log choices arrive as text. Turn a choice like "3" into the number 3.
            selected_log = functions.select_log(int(option))
            # The last threat level belongs to the previous selection.
            threat_level = None
            if selected_log is not None:
                terminal.insert(tk.END, "\n" + selected_log + "\n")

    elif option == "0":
        window.destroy()
        return "break"

    elif option == "1":
      current_menu = "logs"

      terminal.insert(tk.END, """
Available SSH Logs
----------------------------------------
1)  Dec 01 14:20:01
2)  Dec 01 14:21:05
3)  Dec 01 14:21:09
4)  Dec 01 14:21:14
5)  Dec 01 14:25:02
6)  Dec 01 14:30:11
7)  Dec 01 14:30:16
8)  Dec 01 14:35:22
9)  Dec 01 14:40:03
10) Dec 01 14:45:17

 Type "exit" to return to the main menu.
""")

    elif option == "2":
        if selected_log is None:
            terminal.insert(tk.END, "\nSelect a log first.\n")
        else:
            # Put the four values returned by get_log_info() into four variables.
            username, ip_address, port, status = functions.get_log_info(selected_log)

            # Calculate the threat level
            threat_level = functions.calculate_threat_level(selected_log)

            # Display the results
            terminal.insert(tk.END, f"\nUsername: {username}\n")
            terminal.insert(tk.END, f"IP Address: {ip_address}\n")
            terminal.insert(tk.END, f"Port: {port}\n")
            terminal.insert(tk.END, f"Login Status: {status}\n")
            terminal.insert(tk.END, f"Threat Level: {threat_level}\n")

    elif option == "3":
        if selected_log is None or threat_level is None:
            terminal.insert(tk.END, "\nAnalyze a log first.\n")
        else:
            functions.save_result(selected_log, threat_level)
            terminal.insert(tk.END, "\nResult saved successfully.\n")

    elif option == "4":
        history = functions.view_history()
        if len(history) == 0:
            terminal.insert(tk.END, "\nNo saved results yet.\n")
        else:
            # Each saved result is a pair. The loop puts the two values into log and threat.
            for log, threat in history:
                terminal.insert(tk.END, "\n" + log + "\n", "log")
                terminal.insert(tk.END, "Threat Level: " + threat + "\n")

    elif option == "5":
        low, medium, high = functions.view_statistics()
        terminal.insert(tk.END, f"\nLOW: {low}\n")
        terminal.insert(tk.END, f"MEDIUM: {medium}\n")
        terminal.insert(tk.END, f"HIGH: {high}\n")

    elif option == "6":
        terminal.insert(tk.END, "\nBanned IP Addresses:\n")
        for ip in banned_ips:
            terminal.insert(tk.END, ip + "\n")

    else:
        terminal.insert(tk.END, "\nInvalid option.\n")

    # Display the menu again
    if current_menu == "main":
        terminal.insert(tk.END, menu)
    else:
        terminal.insert(tk.END, '\nSelect a log or type "exit" to return to the main menu: ')
    # Put the input mark and typing cursor after the new prompt, then scroll to it.
    terminal.mark_set("input_start", "end-1c")
    terminal.mark_set("insert", "end-1c")
    terminal.see(tk.END)

    # We already handled Enter, so skip Tkinter's usual newline.
    return "break"


# Run handle_input whenever Enter is pressed
terminal.bind("<Return>", handle_input)

# Keep the window running
window.mainloop()
