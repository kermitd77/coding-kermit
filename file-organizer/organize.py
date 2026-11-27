from pathlib import Path
import shutil

DOWNLOADS = Path.home() / "Downloads"
TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".mov", ".mkv"],
    "Music": [".mp3", ".wav", ".flac"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Archives": [".zip", ".rar", ".7z"],
    "Installers": [".exe", ".msi"],
}


def folder_for(file):
    for folder, extensions in TYPES.items():
        if file.suffix.lower() in extensions:
            return folder
    return "Other"


for file in DOWNLOADS.iterdir():
    if file.is_file():
        target = DOWNLOADS / folder_for(file)
        target.mkdir(exist_ok=True)
        dest = target / file.name
        n = 1
        while dest.exists():
            dest = target / f"{file.stem} ({n}){file.suffix}"
            n += 1
        shutil.move(file, dest)
        print(f"{file.name}  ->  {target.name}")
