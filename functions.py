from data import ssh_logs, banned_ips, history

# Giovanni's functions

def select_log(choice):
    # The menu starts at 1 and has one choice for each log in the list.
    total_logs = len(ssh_logs)

    valid_min = 1
    valid_max = total_logs

    if choice >= valid_min and choice <= valid_max:
        # Python lists start at 0, so menu choice 1 uses index 0.
        return ssh_logs[choice - 1]
    else:
        # None tells the menu that this choice did not select a log.
        return None
    
def save_result(log, threat_level):
    # Keep the original log and its threat level together in one list.
    result = [log, threat_level]
    # Append adds this result to the end of the shared history list.
    history.append(result)

def view_history():
    # Give the menu the saved results so it can display them.
    return history

# Abdelrahman's functions

def get_log_info(log):
    # split() turns the log string into a list of words.
    fields = log.split()
    # Index 5 is the sixth word because Python starts counting at 0.
    status = fields[5]
    # Negative indexes count from the right. In "... port 48322 ssh2",
    # ssh2 is the last word (-1), so 48322 is one word before it (-2).
    username = fields[-6]
    ip_address = fields[-4]
    port = fields[-2]
    # The menu reads these four values in this order.
    return username, ip_address, port, status

def calculate_threat_level(log):
    # We only need the IP and status here. The underscores are values we skip.
    _, ip_address, _, status = get_log_info(log)

    # Check the banned list first, since even a successful login can be HIGH.
    if ip_address in banned_ips:
        return "HIGH"
    # SSH logs use "Accepted" for a successful login.
    if status == "Accepted":
        return "LOW"

    # Count failed logins from the same IP in the sample logs.
    failed_attempts = 0
    for entry in ssh_logs:
        _, entry_ip, _, entry_status = get_log_info(entry)
        if entry_ip == ip_address and entry_status == "Failed":
            failed_attempts += 1

    if failed_attempts >= 3:
        return "HIGH"
    # Fewer than three failures means MEDIUM for this failed login.
    return "MEDIUM"

def view_statistics():
    # Start all three counters at zero, including when history is empty.
    low = 0
    medium = 0
    high = 0

    # Each saved pair has two items. Python puts them into log and threat_level.
    for log, threat_level in history:
        # += 1 adds one to the current count.
        if threat_level == "LOW":
            low += 1
        elif threat_level == "MEDIUM":
            medium += 1
        elif threat_level == "HIGH":
            high += 1

    # The menu expects the totals in LOW, MEDIUM, HIGH order.
    return low, medium, high
