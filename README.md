README.txt
PDF Splitter and Merger

A script I made that can do two things with PDF files. First it
can extract specific pages out of a PDF and save them as a new file.
Second it can take two separate PDF files and merge them together
into one. I made it to practice working with files in Python.

Language: Python
Library: PyPDF2 (handles all the reading, splitting, and merging of PDFs)

Notes:
- Install the library first by running: pip install PyPDF2
- For the splitter, change the range numbers to pick which pages
  you want to pull out (pages start counting from 0, not 1).
- For the merger, swap file1.pdf and file2.pdf with your actual
  file names.
- Both output files get saved in the same folder as the script.
