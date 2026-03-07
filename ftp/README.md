# Python FTP Client & Server

A simple Python-based FTP project demonstrating client-server networking using `pyftpdlib` and `ftplib`.  
This project allows uploading, downloading, and listing files over a local FTP server.

---

## Features

- Custom FTP server with a welcome message  
- List files in the server directory (`nlst` and `dir`)  
- Download files from the server (`RETR`)  
- Upload files to the server (`STOR`)  
- Virtual server root for secure file access  
- Works on Windows (tested) and Linux

---

## Installation

1. Clone the repository:

```bash
git clone <repo-url>