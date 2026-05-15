import yt_dlp
import os

def download_video(url, index, total_links, output_dir, log_file):
    ydl_opts = {
        'format': 'best',
        'outtmpl': os.path.join(output_dir, f'video_temp_{index:05d}.%(ext)s'),
        'ignoreerrors': True,
        'cookiefile': 'cookies.txt' if os.path.exists('cookies.txt') else None,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            print(f"\n[+] Processing Video {index}/{total_links}: {url}")
            info = ydl.extract_info(url, download=True)
            
            if info is None:
                print(f"[-] Failed to extract info for {url}")
                return

            # Rename to final format
            ext = info.get('ext', 'mp4')
            temp_path = os.path.join(output_dir, f"video_temp_{index:05d}.{ext}")
            final_name = f"video {index}.{ext}"
            final_path = os.path.join(output_dir, final_name)

            if os.path.exists(temp_path):
                if os.path.exists(final_path): os.remove(final_path)
                os.rename(temp_path, final_path)

            title = info.get('title', 'N/A')
            description = info.get('description', 'N/A')
            upload_date = info.get('upload_date', 'N/A')
            
            if upload_date and len(upload_date) == 8:
                upload_date = f"{upload_date[:4]}-{upload_date[4:6]}-{upload_date[6:]}"

            # Append to text.txt in the requested format
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(f"video {index} \n")
                f.write(f"titile : {title}\n")
                f.write(f"description : {description}\n")
                f.write(f"date : {upload_date}\n\n")
            
            print(f"[*] Success: Saved as '{final_name}'")
        except Exception as e:
            print(f"[!] Error: {e}")

def main():
    output_dir = 'videos'
    log_file = 'text.txt'
    links_file = 'link.text' # User's specific file name

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    if not os.path.exists(links_file):
        print(f"Error: '{links_file}' not found.")
        return

    with open(links_file, 'r') as f:
        urls = [line.strip() for line in f if line.strip() and line.startswith('http')]

    total_links = len(urls)
    print(f"Found {total_links} links in {links_file}. Starting...")

    # Clear log file
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write("") 

    for i, url in enumerate(urls, 1):
        download_video(url, i, total_links, output_dir, log_file)

    print(f"\n[Done] All videos are in '{output_dir}' and metadata in '{log_file}'.")

if __name__ == "__main__":
    main()
