#!/usr/bin/env python3
"""Recolour nord-pixel.png by replacing its six-colour indexed PNG palette.

Uses the portfolio's build-backdrops.py colour ramps for shared themes. PNG pixel
indices, compression, dimensions and every other chunk remain byte-for-byte intact.
Only palette bytes and their checksum change. No image libraries are needed.
"""
from pathlib import Path
import struct
import zlib

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'config/.config/hypr/wallpapers/current/nord-pixel.png'
OUT_DIR = ROOT / 'config/.config/desktop-theme/wallpapers'

# Shared ramps come from ~/dev/other/portfolio/scripts/build-backdrops.py.
# Latte reverses the ramp so the artwork fits the light desktop palette.
RAMPS = {
    'tokyo-night': ('#14151f', '#414a72'),
    'gruvbox': ('#1e1c1a', '#574c3c'),
    'catppuccin-mocha': ('#14141f', '#454764'),
    'everforest': ('#1f262a', '#4b5a54'),
    'catppuccin-latte': ('#f2f4f8', '#8f93a6'),
    'dracula': ('#1b1c26', '#514560'),
    'catppuccin-frappe': ('#20232f', '#535974'),
    'catppuccin-macchiato': ('#191b28', '#4b506c'),
}


def rgb(value):
    return tuple(int(value[i:i+2], 16) for i in (1, 3, 5))


def recolor(image, shadow, highlight):
    if len(image) < 33 or image[:8] != b'\x89PNG\r\n\x1a\n' or image[25] != 3:
        raise ValueError('Expected an indexed PNG source image.')
    offset = 8
    while offset + 12 <= len(image):
        length = struct.unpack('!I', image[offset:offset+4])[0]
        kind = image[offset+4:offset+8]
        if offset + length + 12 > len(image):
            raise ValueError('Truncated PNG chunk.')
        if kind == b'PLTE':
            palette = bytearray(image[offset+8:offset+8+length])
            if length != 18:
                raise ValueError('Expected the original six-colour wallpaper palette.')
            order = sorted(range(6), key=lambda i: sum(v*w for v,w in zip(palette[i*3:i*3+3], (.2126, .7152, .0722))))
            a, b = rgb(shadow), rgb(highlight)
            for rank, index in enumerate(order):
                for channel in range(3):
                    palette[index*3+channel] = round(a[channel] + rank/5 * (b[channel]-a[channel]))
            chunk = kind + palette
            return image[:offset+4] + chunk + struct.pack('!I', zlib.crc32(chunk)) + image[offset+length+12:]
        offset += length + 12
    raise ValueError('Source PNG has no palette.')


def main():
    image = SOURCE.read_bytes()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / 'nord.png').write_bytes(image)
    for slug, (shadow, highlight) in RAMPS.items():
        (OUT_DIR / (slug+'.png')).write_bytes(recolor(image, shadow, highlight))


if __name__ == '__main__':
    main()
