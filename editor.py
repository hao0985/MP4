Python
from moviepy.editor import VideoFileClip

def process_factory_video(input_path="input_video.mp4", output_path="factory_short_output.mp4"):
    print("正在載入影片...")
    clip = VideoFileClip(input_path)

    # 自動將橫式影片裁切為 9:16 直式短影音尺寸 (適用於 Reels / TikTok)
    w, h = clip.size
    target_width = int(h * (9 / 16))

    if w > target_width:
        x_center = w / 2
        x1 = x_center - (target_width / 2)
        x2 = x_center + (target_width / 2)
        clip = clip.crop(x1=x1, y1=0, x2=x2, y2=h)

    print("正在匯出處理後的直式短影音...")
    clip.write_videofile(
        output_path, 
        codec="libx264", 
        audio_codec="aac", 
        fps=30
    )
    print(f"剪輯完成！檔案已儲存至：{output_path}")

if __name__ == "__main__":
    process_factory_video("input_video.mp4", "factory_short_output.mp4")
