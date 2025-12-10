from datetime import datetime

def write_log(task_name, task_status, log_file="task_log.txt"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp} | Task: {task_name} | Status: {task_status}\n"
    
    with open(log_file, "a") as file:  
        file.write(log_entry)

write_log("Read Employee Excel", "Success")
write_log("Call Employee API", "Success")
write_log("Write API responses to Excel", "Failed")
