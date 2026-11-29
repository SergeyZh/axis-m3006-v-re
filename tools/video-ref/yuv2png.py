#!/usr/bin/env python3
"""Преобразовать кадр YCbCr 4:2:2 (2 байта на пиксель) в PNG без внешних библиотек.

  yuv2png.py FILE WIDTH HEIGHT OUT.png [--order UYVY|YUYV|VYUY|YVYU] [--gray] [--skip N] [--step 2]

--step 2 прореживает кадр вдвое по обеим осям (по умолчанию), --gray выводит только яркость.
"""
import argparse
import struct
import zlib


def write_png(path, width, height, rows, channels):
    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + bytes(r) for r in rows)
    with open(path, "wb") as out:
        out.write(b"\x89PNG\r\n\x1a\n")
        out.write(chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2 if channels == 3 else 0, 0, 0, 0)))
        out.write(chunk(b"IDAT", zlib.compress(raw, 6)))
        out.write(chunk(b"IEND", b""))


def clamp(v):
    return 0 if v < 0 else 255 if v > 255 else int(v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("width", type=int)
    ap.add_argument("height", type=int)
    ap.add_argument("out")
    ap.add_argument("--order", default="UYVY")
    ap.add_argument("--gray", action="store_true")
    ap.add_argument("--skip", type=int, default=0)
    ap.add_argument("--step", type=int, default=2)
    args = ap.parse_args()
    buf = open(args.file, "rb").read()
    iy0, iy1 = [i for i, c in enumerate(args.order) if c == "Y"]
    iu, iv = args.order.index("U"), args.order.index("V")
    rows = []
    for y in range(0, args.height, args.step):
        base = args.skip + y * args.width * 2
        row = []
        for x in range(0, args.width, 2 * max(1, args.step // 2) if args.step > 1 else 2):
            q = base + x * 2
            ys = (buf[q + iy0],) if args.step > 1 else (buf[q + iy0], buf[q + iy1])
            u, v = buf[q + iu] - 128, buf[q + iv] - 128
            for yy in ys:
                if args.gray:
                    row.append(yy)
                else:
                    row += [clamp(yy + 1.402 * v), clamp(yy - 0.344 * u - 0.714 * v), clamp(yy + 1.772 * u)]
        rows.append(row)
    width = len(rows[0]) // (1 if args.gray else 3)
    write_png(args.out, width, len(rows), rows, 1 if args.gray else 3)


if __name__ == "__main__":
    main()
