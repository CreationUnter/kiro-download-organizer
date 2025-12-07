import os
import shutil

# Path to your Downloads folder
DOWNLOADS = os.path.join(os.path.expanduser("~"), "Downloads")

# File type categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Documents": [".doc", ".docx", ".txt"],
    "PDFs": [".pdf"],
    "Archives": [".zip", ".rar", ".7z"],
    "Software": [".exe", ".msi"],
}

def organize_downloads():
    for file_name in os.listdir(DOWNLOADS):
        src = os.path.join(DOWNLOADS, file_name)

        if os.path.isdir(src):
            continue  # Skip folders

        file_ext = os.path.splitext(file_name)[1].lower()

        moved = False
        for folder, extensions in FILE_TYPES.items():
            if file_ext in extensions:
                folder_path = os.path.join(DOWNLOADS, folder)
                os.makedirs(folder_path, exist_ok=True)
                shutil.move(src, folder_path)
                print(f"Moved: {file_name} → {folder}")
                moved = True
                break

        if not moved:
            other_path = os.path.join(DOWNLOADS, "Others")
            os.makedirs(other_path, exist_ok=True)
            shutil.move(src, other_path)
            print(f"Moved: {file_name} → Others")

if __name__ == "__main__":
    organize_downloads()
    print("🎉 Downloads organized successfully!")
