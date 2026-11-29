#!/usr/bin/env python3
"""Преобразовать сырой кадр захвата ARTPEC-4 (Bayer, 12 бит, плотная упаковка LE: 3 байта на 2 пикселя)
в PNG без внешних библиотек.

  raw2png.py RAW WIDTH HEIGHT OUT.png [--order BGGR|GBRG|GRBG|RGGB] [--gray] [--gain G]

По умолчанию выполняется биннинг 2x2 (половинное разрешение, RGB) с гамма-коррекцией.
"""
import argparse
import struct
import zlib


def write_png(path, width, height, rows, channels):
    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + bytes(r) for r in rows)
    color = 2 if channels == 3 else 0
    with open(path, "wb") as out:
        out.write(b"\x89PNG\r\n\x1a\n")
        out.write(chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, color, 0, 0, 0)))
        out.write(chunk(b"IDAT", zlib.compress(raw, 6)))
        out.write(chunk(b"IEND", b""))


def unpack_row(buf, offset, width):
    row = [0] * width
    for i in range(width // 2):
        b0, b1, b2 = buf[offset + 3 * i], buf[offset + 3 * i + 1], buf[offset + 3 * i + 2]
        row[2 * i] = b0 | (b1 & 0x0F) << 8
        row[2 * i + 1] = b1 >> 4 | b2 << 4
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raw")
    ap.add_argument("width", type=int)
    ap.add_argument("height", type=int)
    ap.add_argument("out")
    ap.add_argument("--order", default="BGGR")
    ap.add_argument("--gray", action="store_true", help="полное разрешение, без демозаики")
    ap.add_argument("--gain", type=float, default=1.0)
    ap.add_argument("--black", type=int, default=0)
    ap.add_argument("--skip", type=int, default=0, help="байт пропустить в начале файла")
    args = ap.parse_args()
    buf = open(args.raw, "rb").read()
    stride = args.width * 3 // 2
    lut = [min(255, int(255 * (min(1.0, max(0, v - args.black) * args.gain / 4095.0)) ** (1 / 2.2))) for v in range(4096)]
    if args.gray:
        rows = [[lut[v] for v in unpack_row(buf, args.skip + y * stride, args.width)] for y in range(args.height)]
        write_png(args.out, args.width, args.height, rows, 1)
        return
    pos = {c: [] for c in "RGB"}
    for i, c in enumerate(args.order):
        pos[c].append((i // 2, i % 2))
    rows = []
    for y in range(0, args.height, 2):
        two = [unpack_row(buf, args.skip + (y + d) * stride, args.width) for d in (0, 1)]
        out = []
        for x in range(0, args.width, 2):
            r = two[pos["R"][0][0]][x + pos["R"][0][1]]
            b = two[pos["B"][0][0]][x + pos["B"][0][1]]
            g = (two[pos["G"][0][0]][x + pos["G"][0][1]] + two[pos["G"][1][0]][x + pos["G"][1][1]]) // 2
            out += [lut[r], lut[g], lut[b]]
        rows.append(out)
    write_png(args.out, args.width // 2, args.height // 2, rows, 3)


if __name__ == "__main__":
    main()
