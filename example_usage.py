"""
Example script showing how to use the audio merger programmatically
"""

from Merge import merge_audio_files
import os

# Example 1: Merge audio files from a list
def example_basic_merge():
    """Basic example: merge two audio files"""
    audio_files = [
        "audio1.mp3",
        "audio2.mp3",
        "audio3.mp3"
    ]
    
    output_file = "my_merged_audio.mp3"
    
    merge_audio_files(audio_files, output_file)


# Example 2: Merge all MP3 files in a directory
def example_merge_directory():
    """Example: merge all MP3 files from a directory"""
    directory = "./audio_files"
    
    # Get all MP3 files in the directory
    audio_files = [
        os.path.join(directory, f) 
        for f in os.listdir(directory) 
        if f.endswith('.mp3')
    ]
    
    # Sort files for consistent ordering
    audio_files.sort()
    
    if len(audio_files) >= 2:
        merge_audio_files(audio_files, "merged_all.mp3")
    else:
        print("Not enough audio files found in directory")


# Example 3: Merge with absolute paths
def example_merge_absolute_paths():
    """Example: merge audio files with full absolute paths"""
    audio_files = [
        "/home/user/Music/song1.mp3",
        "/home/user/Music/song2.mp3",
        "/home/user/Music/song3.wav",
    ]
    
    output_file = "/home/user/Music/merged_collection.mp3"
    
    merge_audio_files(audio_files, output_file)


if __name__ == "__main__":
    # Run example 1
    print("Running Example 1: Basic merge")
    # example_basic_merge()
    
    # Run example 2
    print("\nRunning Example 2: Merge directory")
    # example_merge_directory()
    
    # Run example 3
    print("\nRunning Example 3: Absolute paths")
    # example_merge_absolute_paths()
    
    print("\nUncomment the example you want to run in the main block!")
