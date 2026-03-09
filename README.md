\# 🗂️ File Organizer CLI



A simple command-line tool that automatically organizes files into folders based on their file type.



\## Features



\- Automatically sorts files into categories

\- Supports images, documents, videos, audio, archives, and code

\- Dry-run mode to preview changes safely

\- Works from the command line



\## Usage



Preview changes (no files moved):



python main.py path/to/folder --dry-run



Organize files:



python main.py path/to/folder



\## Example



Before:



folder/

photo.jpg

document.pdf

song.mp3



After running the tool:



folder/

Images/photo.jpg

Documents/document.pdf

Audio/song.mp3



\## Categories



| Category | Extensions |

|--------|--------|

| Images | jpg, png, gif |

| Audio | mp3, wav, flac |

| Videos | mp4, mov, avi |

| Documents | pdf, docx, txt |

| Archives | zip, rar, tar |

| Code | py, js, html |



\## Requirements



Python 3.8+



\## License



MIT

