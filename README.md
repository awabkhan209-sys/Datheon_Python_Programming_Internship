
# Automated File Organizer 📁

## Project Overview
Automated File Organizer is a Python-based desktop utility designed to organize cluttered directories such as the Downloads folder.

It automatically scans files, identifies their extensions, creates category folders, and moves files into their respective locations.

## Features
- Automatically scans directory files.
- Organizes Documents, Images, Videos, Archives, and Code.
- Creates category folders dynamically.
- Handles duplicate filenames safely.
- Handles permission exceptions.
- Displays an execution summary.
- Supports unknown file extensions through an Others folder.

## Technologies Used
- Python 3
- os
- shutil
- pathlib

## Project Structure

File-Organizer/
│
├── organizer.py
└── README.md

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder.
4. Run the following command:

python organizer.py

5. Enter the folder path you want to organize.

Example:

C:\Users\YourName\Downloads

## File Categories

| Category | Extensions |
|---|---|
| Documents | PDF, DOCX, TXT |
| Images | JPG, PNG, GIF |
| Videos | MP4, AVI, MOV |
| Archives | ZIP, RAR, 7Z |
| Code | PY, CPP, JAVA |
| Others | Remaining files |

## Exception Handling
The project handles:
- PermissionError
- FileExistsError through unique filename generation
- Other file operation errors

## Learning Outcomes
- File handling in Python
- Directory management
- Exception handling
- Dictionaries and functions
- Automation using Python libraries

## Author
Awab Khan

Python Programming Project
