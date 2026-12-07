
import tkinter as tk
from tkinter import filedialog, messagebox
import pygame
import os

# Initialize pygame mixer
pygame.mixer.init()

# Main window
root = tk.Tk()
root.title("Python Music Player")
root.geometry("550x450")
root.configure(bg="#202020")
root.resizable(False, False)

# Playlist
playlist = []
current_song = 0
paused = False

# ---------------- FUNCTIONS ----------------

def add_songs():
    files = filedialog.askopenfilenames(
        title="Select Music",
        filetypes=[("MP3 Files", "*.mp3"),
                   ("WAV Files", "*.wav"),
                   ("All Files", "*.*")]
    )

    for file in files:
        if file not in playlist:
            playlist.append(file)
            song_list.insert(tk.END, os.path.basename(file))


def play_song(index=None):
    global current_song, paused

    if not playlist:
        messagebox.showwarning("Warning", "Please add songs first!")
        return

    if index is not None:
        current_song = index

    try:
        pygame.mixer.music.load(playlist[current_song])
        pygame.mixer.music.play()
        paused = False

        song_name.config(
            text=os.path.basename(playlist[current_song])
        )

        song_list.selection_clear(0, tk.END)
        song_list.selection_set(current_song)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def pause_song():
    global paused

    if pygame.mixer.music.get_busy():
        pygame.mixer.music.pause()
        paused = True


def resume_song():
    global paused

    if paused:
        pygame.mixer.music.unpause()
        paused = False


def stop_song():
    global paused

    pygame.mixer.music.stop()
    paused = False
    song_name.config(text="Music Stopped")


def next_song():
    global current_song

    if playlist:
        current_song = (current_song + 1) % len(playlist)
        play_song(current_song)


def previous_song():
    global current_song

    if playlist:
        current_song = (current_song - 1) % len(playlist)
        play_song(current_song)


def play_selected(event):
    selected = song_list.curselection()

    if selected:
        play_song(selected[0])


def remove_song():
    global current_song

    selected = song_list.curselection()

    if selected:
        index = selected[0]

        if index == current_song:
            stop_song()
        elif index < current_song:
            current_song -= 1

        playlist.pop(index)
        song_list.delete(index)

        if playlist:
            current_song = min(current_song, len(playlist) - 1)
        else:
            current_song = 0
            song_name.config(text="No Song Selected")


def close_app():
    pygame.mixer.music.stop()
    pygame.mixer.quit()
    root.destroy()


# ---------------- GUI DESIGN ----------------

title = tk.Label(
    root,
    text="🎵 MY MUSIC PLAYER",
    font=("Arial", 22, "bold"),
    bg="#202020",
    fg="white"
)
title.pack(pady=15)

song_name = tk.Label(
    root,
    text="No Song Selected",
    font=("Arial", 12),
    bg="#202020",
    fg="#00ff99"
)
song_name.pack(pady=10)

# Playlist frame
frame = tk.Frame(root, bg="#202020")
frame.pack(pady=5)

song_list = tk.Listbox(
    frame,
    width=55,
    height=10,
    bg="#333333",
    fg="white",
    font=("Arial", 10),
    selectbackground="#00aa77"
)
song_list.pack()

song_list.bind("<Double-Button-1>", play_selected)

# Add and remove buttons
manage_frame = tk.Frame(root, bg="#202020")
manage_frame.pack(pady=10)

tk.Button(
    manage_frame,
    text="Add Songs",
    width=12,
    command=add_songs,
    bg="#008cba",
    fg="white"
).grid(row=0, column=0, padx=5)

tk.Button(
    manage_frame,
    text="Remove Song",
    width=12,
    command=remove_song,
    bg="#cc4444",
    fg="white"
).grid(row=0, column=1, padx=5)

# Music controls
control_frame = tk.Frame(root, bg="#202020")
control_frame.pack(pady=15)

buttons = [
    ("⏮ Previous", previous_song),
    ("▶ Play", play_song),
    ("⏸ Pause", pause_song),
    ("▶ Resume", resume_song),
    ("⏹ Stop", stop_song),
    ("⏭ Next", next_song)
]

for i, (text, command) in enumerate(buttons):
    tk.Button(
        control_frame,
        text=text,
        width=9,
        command=command,
        bg="#444444",
        fg="white",
        font=("Arial", 9, "bold")
    ).grid(row=0, column=i, padx=2)

# Footer
footer = tk.Label(
    root,
    text="Developed using Python Tkinter + Pygame",
    bg="#202020",
    fg="gray",
    font=("Arial", 9)
)
footer.pack(side=tk.BOTTOM, pady=10)

root.protocol("WM_DELETE_WINDOW", close_app)

root.mainloop()
