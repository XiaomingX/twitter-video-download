import os
import requests
import bs4
from tqdm import tqdm
from pathlib import Path
import time

def download_video(video_url, output_file_name) -> None:
    response = requests.get(video_url, stream=True)
    total_size = int(response.headers.get("content-length", 0))
    block_size = 1024
    progress_bar = tqdm(total=total_size, unit="B", unit_scale=True)
    download_path = os.path.join(os.getcwd(), output_file_name)
    with open(download_path, "wb") as video_file:
        for data_chunk in response.iter_content(block_size):
            progress_bar.update(len(data_chunk))
            video_file.write(data_chunk)

    progress_bar.close()
    print("视频成功下载！")
    print("视频保存路径：" + download_path)

def download_twitter_video(twitter_post_url):
    api_request_url = f"https://twitsave.com/info?url={twitter_post_url}"
    response = requests.get(api_request_url)
    page_content = bs4.BeautifulSoup(response.text, "html.parser")
    download_section = page_content.find_all("div", class_="origin-top-right")[0]
    quality_links = download_section.find_all("a")
    highest_quality_video_url = quality_links[0].get("href")
    timestamp = int(time.time())
    video_file_name = f"{timestamp}.mp4"
    download_video(highest_quality_video_url, video_file_name)

def main():
    download_twitter_video("https://x.com/readswithravi/status/2007511934011351360")

if __name__ == "__main__":
    main()


