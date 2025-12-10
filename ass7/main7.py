# File Overwrite Detection
# Monitor a folder and trigger an action if an existing PDF file is overwritten.

import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os

class PDFOverwriteHandler(FileSystemEventHandler):

    def on_modified(self, event):
        # Trigger only when a file (not a folder) is modified
        if not event.is_directory and event.src_path.lower().endswith(".pdf"):
            print(f"PDF Overwritten: {event.src_path}")

    def on_created(self, event):
        # Trigger when a NEW pdf appears (optional)
        if not event.is_directory and event.src_path.lower().endswith(".pdf"):
            print(f"📄 New PDF Created: {event.src_path}")


def monitor_pdf_overwrite(folder_path):
    event_handler = PDFOverwriteHandler()
    observer = Observer()
    observer.schedule(event_handler, folder_path, recursive=False)
    observer.start()

    print(f"🔍 Monitoring PDF overwrite in: {folder_path}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()


folder_to_monitor = r"C:\Users\signity\Documents\Python_Assessment"  
monitor_pdf_overwrite(folder_to_monitor)
