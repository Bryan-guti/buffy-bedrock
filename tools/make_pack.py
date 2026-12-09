#!/usr/bin/env python3
"""Build the Buffy Bedrock resource pack.

No third party library: PNG files are written with zlib from the
standard library, so this runs on a bare Python 3.
"""

import json
import math
import os
import struct
import zipfile
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PACK = os.path.join(ROOT, "pack")
OUT = os.path.join(os.path.dirname(ROOT), "Buffy-Bedrock.mcpack")

HEADER_UUID = "6d1f5c2a-8b47-4c19-9f3e-2a6d0b7c5e11"
MODULE_UUID = "b39a7e64-1d05-4f2b-8c77-51e93f0a6d42"


def png(path, w, h, pixel):
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        for x in range(w):
            raw.extend(pixel(x, y))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    out = b"\x89PNG\r\n\x1a\n"
    out += chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
    out += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    out += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(out)


def clamp8(v):
    return max(0, min(255, int(v)))


def make_sun(path):
    w = h = 32
    cx = cy = 15.5

    def px(x, y):
        d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
        core = max(0.0, min(1.0, (11.0 - d) / 4.0))
        glow = max(0.0, 1.0 - d / 15.5) ** 2.6
        a = core * 255 + glow * 60
        r = 255
        g = 250 - 20 * (1.0 - core)
        b = 235 - 90 * (1.0 - core)
        return (clamp8(r), clamp8(g), clamp8(b), clamp8(a))

    png(path, w, h, px)


def make_icon(path):
    w = h = 128

    def px(x, y):
        # Pale sky at the top, deeper blue at the bottom.
        t = y / (h - 1.0)
        r = 120 + 60 * (1.0 - t)
        g = 172 + 55 * (1.0 - t)
        b = 240 + 15 * (1.0 - t)

        # Soft sun in the upper right.
        d = ((x - 96) ** 2 + (y - 34) ** 2) ** 0.5
        if d < 30:
            k = max(0.0, 1.0 - d / 30.0) ** 1.8
            r = r + (255 - r) * k
            g = g + (250 - g) * k
            b = b + (232 - b) * k

        # Dark blue water at the bottom, with two waves.
        wave = 84 + 5 * math.sin(x * 0.09) + 3 * math.sin(x * 0.21 + 2.0)
        if y > wave:
            deep = (y - wave) / (h - wave)
            r = 22 + 26 * (1.0 - deep)
            g = 74 + 44 * (1.0 - deep)
            b = 128 + 52 * (1.0 - deep)
            if y - wave < 3:
                r, g, b = r + 60, g + 60, b + 60

        return (clamp8(r), clamp8(g), clamp8(b), 255)

    png(path, w, h, px)


BIOMES = {
    "plains": "#7FB2FF", "forest": "#7CADF5", "flower_forest": "#80B2F8",
    "birch_forest": "#80B4F6", "taiga": "#77A9F0", "snowy_plains": "#8CBDFF",
    "snowy_taiga": "#88B8FA", "mountains": "#6FA3F2", "jagged_peaks": "#6B9FEF",
    "desert": "#8FC1FF", "savanna": "#83B6F9", "jungle": "#7CB6F2",
    "swamp": "#79A9E8", "badlands": "#8CAEEF", "beach": "#84B9FA",
}


def make_biomes(path):
    data = {"biomes": {}}
    for name, sky in BIOMES.items():
        data["biomes"][name] = {
            "sky_color": sky,
            "fog_color": "#AFCDEE",
            "water_surface_color": "#2E74C8",
            "water_fog_color": "#0B2A48",
        }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


def make_manifest(path):
    manifest = {
        "format_version": 2,
        "header": {
            "name": "Buffy Bedrock",
            "description": "Color del cielo, niebla y agua, y un sol suave. Version Bedrock de Buffy Ultra.",
            "uuid": HEADER_UUID,
            "version": [1, 0, 0],
            "min_engine_version": [1, 21, 0],
        },
        "modules": [{
            "type": "resources",
            "uuid": MODULE_UUID,
            "version": [1, 0, 0],
        }],
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")


def main():
    for sub in ("textures/environment",):
        os.makedirs(os.path.join(PACK, sub), exist_ok=True)

    make_manifest(os.path.join(PACK, "manifest.json"))
    make_biomes(os.path.join(PACK, "biomes_client.json"))
    make_icon(os.path.join(PACK, "pack_icon.png"))
    make_sun(os.path.join(PACK, "textures/environment/sun.png"))

    if os.path.exists(OUT):
        os.remove(OUT)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for base, _, files in os.walk(PACK):
            for name in sorted(files):
                full = os.path.join(base, name)
                z.write(full, os.path.relpath(full, PACK))
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
