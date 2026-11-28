# Project Idea: File organizer

# It is going to be a script, when we run it, it sorts and organizes file in different
# folder accordingly. 

# It should work automatically. Keep listening for a file dropping in some particular
# locations, and then move them to the folder we want. 


# 1. Something that always run


# Scope:
#     - It will watch over some folder [input]
#     - It will keep the files organized 


# abc
#     - images
#     - videos
#     - pdfs
#     - text files

# We will implement notification which can toggled. 


# How to implement:

# - How to watch over or listen to changes in a directory/folder in your file
# system. 

# - file system API from python to get the file, move it to a different location in
# the file system and then sort it out. 

# - We need to show a menu to user so that they can select some defaults.

import shutil
import time
from pathlib import Path
from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

FOLDER_TYPES = {
    "images": {".jpg", ".jpeg", ".png", ".gif"},
    "videos": {".mp4", ".mov", ".avi"},
    "pdfs": {".pdf"},
    "text_files": {".txt", ".doc", ".docx"},
}


class MyHandler(FileSystemEventHandler):
    def __init__(self, destination):
        self.destination = Path(destination).resolve()
        super().__init__()

    def on_created(self, event):
        if event.is_directory:
            return

        src_path = Path(event.src_path).resolve()
        if self.destination in src_path.parents:
            return

        print(f"File created: {src_path}")

        folder = self.get_folder_by_type(src_path.suffix.lower())
        destination_folder = self.destination / folder
        destination_folder.mkdir(parents=True, exist_ok=True)

        time.sleep(1)
        self.move_file_to_folder(src_path, destination_folder / src_path.name)

        print(f"Total files: {self.count_files()}")

    def count_files(self):
        if not self.destination.exists():
            return 0
        return sum(1 for p in self.destination.rglob("*") if p.is_file())

    def move_file_to_folder(self, src_path, destination_path):
        if not src_path.exists():
            return

        if not destination_path.exists():
            shutil.move(src_path, destination_path)
            print(f"Moved to: {destination_path}")
        else:
            print("File already exists in destination!")

    def get_folder_by_type(self, file_extension):
        for folder, extensions in FOLDER_TYPES.items():
            if file_extension in extensions:
                return folder
        return "others"

# find more things like this to clean up code
# get gitbash installed