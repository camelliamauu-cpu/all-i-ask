import sys
import time
import os

def play_lyrics():
    # Format: (Lirik, Kecepatan Ketik, Jeda Antar Baris)
    lyrics = [
        ("No one knows me like you do", 0.08, 1.2),
        ("And since you're the only one that matters", 0.07, 1.2),
        ("Tell me who do I run to?", 0.1, 1.5),
        ("Look, don't get me wrong", 0.09, 1.2),
        ("I know there is no tomorrow", 0.08, 1.8),
        ("All I ask is", 0.12, 1.5),
        ("If this is my last night with you", 0.08, 1.3),
        ("Hold me like I'm more than just a friend", 0.09, 1.4),
        ("Give me a memory I can use", 0.1, 1.3),
        ("Take me by the hand while we do what lovers do", 0.07, 1.6),
        ("It matters how this ends", 0.12, 1.4),
        ("Cause what if I never love again?", 0.15, 2.5)
    ]

    # Membersihkan layar terminal
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n" * 5)

    for text, char_speed, line_pause in lyrics:
        # Menampilkan lirik satu per satu karakter (efek typing)
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(char_speed)
        
        # Pindah baris dan tunggu sebelum baris berikutnya muncul
        print()
        time.sleep(line_pause)

    print("\n" * 5)

if __name__ == "__main__":
    play_lyrics()