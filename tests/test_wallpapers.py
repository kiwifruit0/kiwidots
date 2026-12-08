"""Themed wallpapers must preserve the original pixel artwork exactly."""
import importlib.util
from pathlib import Path
import struct
import unittest
import zlib

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('wallpapers', REPO/'scripts/generate-theme-wallpapers.py')
wallpapers = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wallpapers)


def chunks(image):
    offset = 8
    result = {}
    while offset < len(image):
        length = struct.unpack('!I', image[offset:offset+4])[0]
        kind = image[offset+4:offset+8]
        data = image[offset+8:offset+8+length]
        crc = struct.unpack('!I', image[offset+8+length:offset+12+length])[0]
        assert zlib.crc32(kind+data) == crc, 'Invalid PNG checksum'
        result.setdefault(kind, []).append(data)
        offset += length+12
    return result


class WallpaperTests(unittest.TestCase):
    def test_nord_is_the_unmodified_original(self):
        self.assertEqual((wallpapers.OUT_DIR/'nord.png').read_bytes(), wallpapers.SOURCE.read_bytes())

    def test_variants_only_change_palette_and_preserve_every_pixel(self):
        original = chunks(wallpapers.SOURCE.read_bytes())
        for slug, (shadow, highlight) in wallpapers.RAMPS.items():
            with self.subTest(theme=slug):
                recolored = chunks((wallpapers.OUT_DIR/(slug+'.png')).read_bytes())
                palette = recolored.pop(b'PLTE')[0]
                self.assertEqual(recolored, {key:value for key,value in original.items() if key != b'PLTE'})
                colors = [tuple(palette[i:i+3]) for i in range(0,len(palette),3)]
                self.assertIn(wallpapers.rgb(shadow),colors)
                self.assertIn(wallpapers.rgb(highlight),colors)
                self.assertNotEqual(palette,original[b'PLTE'][0])

    def test_invalid_source_is_rejected(self):
        for image in (b'not png', b'\x89PNG\r\n\x1a\n', b'\x89PNG\r\n\x1a\n'+bytes(20)):
            with self.assertRaises(ValueError):
                wallpapers.recolor(image,'#000000','#ffffff')
