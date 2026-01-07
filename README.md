
# 📁 File Organizer Pro

**File Organizer Pro** is a lightweight and fully offline Python automation tool that sorts messy files automatically by file type and modification year.  
It’s ideal for freelancers and developers who want to showcase clean, efficient automation in their portfolio.

---

## 🔧 Features

- Automatically categorizes files (Images, PDFs, Documents, Archives, etc.)
- Creates year-based folders automatically (e.g., `2023`, `2024`)
- Safe renaming — prevents overwriting existing files (`file(1).pdf`, `file(2).pdf`)
- Prints a detailed summary report in the terminal
- Generates a full activity log in `log.txt` with timestamps
- Works 100% offline — no external dependencies

---

## 📂 Project Structure

```
FileOrganizerPro/
│
├── input_files/        # Messy files go here
├── organized/          # Clean, structured output
├── file_organizer.py   # Main automation script
├── log.txt             # Execution history
└── README.md           # Project documentation
```

---

## 🚀 How to Use

1. Drop all your unsorted files into the **`input_files/`** folder.  
2. Run the script from your terminal:

   ```bash
   python file_organizer.py
   ```

3. After completion, check the **`organized/`** folder for sorted files.
4. Review the **`log.txt`** for a detailed execution record.

---

## 🧾 Example Output

**Terminal Report:**
```
=== FILE ORGANIZER REPORT ===
Total files processed: 11
3 Images moved
4 Documents moved
1 PDFs moved
1 Spreadsheets moved
1 Archives moved
1 Videos moved
0 Others moved
Time elapsed: 0.02 seconds
=============================
Detailed log saved to: log.txt
```

**Log File Example (`log.txt`):**
```
[2026-01-02 09:41:33] === File Organizer started ===
[2026-01-02 09:41:33] Moved 'photo.jpg' → Images/2024/photo.jpg
[2026-01-02 09:41:33] Moved 'report.docx' → Documents/2024/report.docx
[2026-01-02 09:41:33] Processed 12 files in 0.34 seconds.
[2026-01-02 09:41:33] === File Organizer finished ===
```

---

## 💼 Why This Project Is Portfolio-Ready

- Demonstrates **real-world automation** with file handling and reporting.  
- Clear code with professional logging and documentation.  
- Fully offline, cross-platform, and self-contained.  
- Easy to extend into GUI or EXE versions for client delivery.

---

## 🧑‍💻 Author
**Suhrob – Automation Freelancer**  
Project: *File Organizer Pro*  
Version: `1.1 (CLI + Log)`  
License: MIT
