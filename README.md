# FB Video Downloader 🚀

A simple and efficient Python script to batch download Facebook videos using `yt-dlp`. It automatically extracts video metadata and organizes downloads into a dedicated folder.

## ✨ Features

- **Batch Downloading**: Process multiple links at once from a text file.
- **Metadata Extraction**: Saves video title, description, and upload date to a log file.
- **Auto-Organization**: Automatically renames videos and stores them in a `videos/` directory.
- **Cookie Support**: Support for `cookies.txt` to download videos that require authentication.
- **Robust Error Handling**: Skips problematic links and continues with the rest of the queue.

## 📋 Prerequisites

Ensure you have Python installed on your system. You will also need to install the `yt-dlp` library:

```bash
pip install yt-dlp
```

## 🚀 How to Use

1.  **Prepare your links**: Add the Facebook video URLs you want to download to the `link.text` file, one URL per line.
2.  **Authentication (Optional)**: If you need to download private videos or videos from groups you belong to, place a `cookies.txt` file in the same directory.
3.  **Run the script**:
    ```bash
    python downloader.py
    ```
4.  **Check results**:
    -   Downloaded videos will be in the `videos/` folder.
    -   Metadata for all processed videos will be saved in `text.txt`.

## 📂 File Structure

- `downloader.py`: The main Python script.
- `link.text`: Input file for video URLs.
- `text.txt`: Output file for video metadata (Title, Description, Date).
- `videos/`: Directory where downloaded videos are stored.
- `cookies.txt` (Optional): Used for authenticated downloads.

## 📝 Note

This tool is intended for personal use and for downloading content you have the right to access. Please respect the terms of service of the platforms you are downloading from.

---
*Created with ❤️ for efficient media management.*
