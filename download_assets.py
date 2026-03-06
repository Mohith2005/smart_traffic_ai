import os
import requests
from ultralytics import YOLO

def download_file(url, local_filename):
    print(f"Downloading {url} to {local_filename}...")
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(local_filename, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
    print("Download complete.")

if __name__ == '__main__':
    video_url = "https://github.com/intel-iot-devkit/sample-videos/raw/master/person-bicycle-car-detection.mp4"
    video_path = os.path.join('data', 'traffic_video.mp4')
    if not os.path.exists(video_path):
        download_file(video_url, video_path)
    else:
        print("Video already exists.")
        
    print("Downloading/Saving YOLOv8n model...")
    model = YOLO('yolov8n.pt')
    model_path = os.path.join('models', 'yolov8n.pt')
    if not os.path.exists(model_path):
         os.rename('yolov8n.pt', model_path)
    else:
        print("Model already in models/")
    print("Assets ready.")
