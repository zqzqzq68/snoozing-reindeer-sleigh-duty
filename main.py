"""Entry point: draw the picture and write /output/entry.png.

Falls back to ./entry.png when /output is not writable (local runs).
"""
import os

from scene import draw


def main():
    canvas = draw()
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        size = canvas.save_png(out)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "entry.png")
        size = canvas.save_png(out)
    print(f"wrote {out} ({size} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
