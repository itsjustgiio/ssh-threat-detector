from data import ssh_logs, banned_ips, history

# Giovanni's functions

def select_log(choice):

    total_logs = len(ssh_logs)

    valid_min = 1
    valid_max = total_logs

    if choice >= valid_min and choice <= valid_max:
        return ssh_logs[choice - 1]
    else:
        return None
    
def save_result(log, threat_level):
    result = [log, threat_level]
    history.append(result)

def view_history():
    return history

# Abdelrahman's functions

def get_log_info():
    pass

def calculate_threat_level():
    pass

def view_statistics():
    pass