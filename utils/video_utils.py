import os
import cv2

def is_playable_video(video_path):
    #True when the path is a file that opens as a video and has a frame to show
    if not os.path.isfile(video_path):
        return False
    video=cv2.VideoCapture(video_path)
    try:
        if not video.isOpened():
            return False
        if not video.get(cv2.CAP_PROP_FPS)>0:
            return False
        ret,frame=video.read()
        return bool(ret) and frame is not None
    finally:
        video.release()
