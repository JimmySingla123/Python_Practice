# Folder Monitoring
# Continuously monitor a folder and print a message whenever a new file is created.

import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Create an event handler class
class NewFileHandler(FileSystemEventHandler):
    
    def on_created(self, event):
        if not event.is_directory:
            print(f"New file detected: {event.src_path}")

# Function to monitor a folder
def monitor_folder(path_to_watch):
    event_handler = NewFileHandler()
    observer = Observer()
    observer.schedule(event_handler, path_to_watch, recursive=False)
    observer.start()
    print(f"Monitoring started for folder: {path_to_watch}")

    try:
        while True:
            time.sleep(1)   # keeps program running
    except KeyboardInterrupt:
        observer.stop()

    observer.join()

# Run the monitor
if __name__ == "__main__":
    folder_path = r"C:\Users\signity\Documents\Python_Assessment"   # Change this path
    monitor_folder(folder_path)
