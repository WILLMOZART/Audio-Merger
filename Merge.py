from moviepy.editor import VideoFileClip, concatenate_videoclips

# List your videos here
video_paths = [
    "/home/billy/Videos/666  by THE VOP CHOIR, KASULU.mp4",
    "/home/billy/Videos/666  by THE VOP CHOIR, KASULU.mp4",
]

# Load all clips
clips = [VideoFileClip(v) for v in video_paths]

# Merge them
final_clip = concatenate_videoclips(clips, method="compose")

# Export final video
output_path = "/home/billy/Videos/merged_vop.mp4"
final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac")

print("Merging complete! Output saved as", output_path)
