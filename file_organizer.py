import os
import shutil
from datetime import datetime
import time

# === Step 1. Define main directories ===
INPUT_DIR = "input_files"     # Source folder (messy files)
OUTPUT_DIR = "organized"      # Destination folder (organized result)
LOG_FILE = "log.txt"          # Log file path

# === Step 2. File type mapping by extensions ===
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".txt", ".doc", ".docx", ".odt"],
    "PDFs": [".pdf"],
    "Spreadsheets": [".xls", ".xlsx", ".csv"],
    "Archives": [".zip", ".rar", ".7z"],
    "Videos": [".mp4", ".mkv", ".avi"]
}

# Counters for summary report
stats = {k: 0 for k in FILE_TYPES.keys()}
stats["Others"] = 0
total = 0


def write_log(message):
    """Append a message with timestamp to log.txt."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


def get_category(extension):
    """Return category name based on file extension."""
    for category, ext_list in FILE_TYPES.items():
        if extension.lower() in ext_list:
            return category
    return "Others"


def safe_rename(destination, filename):
    """
    Ensure unique filenames in the destination folder.
    If a file already exists, append a counter: file(1).pdf, file(2).pdf, etc.
    """
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename

    while os.path.exists(os.path.join(destination, new_filename)):
        new_filename = f"{base}({counter}){ext}"
        counter += 1
    return new_filename


def organize_files():
    """Main organizing function."""
    global total

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    start_time = time.time()
    write_log("=== File Organizer started ===")

    for filename in os.listdir(INPUT_DIR):
        file_path = os.path.join(INPUT_DIR, filename)

        if os.path.isfile(file_path):
            total += 1
            ext = os.path.splitext(filename)[1]
            category = get_category(ext)

            # Create category folder
            category_path = os.path.join(OUTPUT_DIR, category)

            # Get modification year of the file
            year = datetime.fromtimestamp(os.path.getmtime(file_path)).strftime("%Y")
            year_path = os.path.join(category_path, year)

            os.makedirs(year_path, exist_ok=True)

            # Safe rename if duplicate
            new_filename = safe_rename(year_path, filename)

            # Move file to its category/year folder
            shutil.move(file_path, os.path.join(year_path, new_filename))
            stats[category] += 1

            # Log the move
            write_log(f"Moved '{filename}' → {category}/{year}/{new_filename}")

    end_time = time.time()
    elapsed = end_time - start_time

    write_log(f"Processed {total} files in {elapsed:.2f} seconds.")
    write_log("=== File Organizer finished ===\n")

    # === Print terminal summary ===
    print("\n=== FILE ORGANIZER REPORT ===")
    print(f"Total files processed: {total}")
    for cat, count in stats.items():
        print(f"{count} {cat} moved")
    print(f"Time elapsed: {elapsed:.2f} seconds")
    print("=============================")
    print(f"Detailed log saved to: {LOG_FILE}\n")


if __name__ == "__main__":
    organize_files()
