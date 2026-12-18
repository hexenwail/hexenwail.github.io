#!/usr/bin/env python3
"""mdlskin.py: list, export and replace the skins inside a Hexen II .mdl.

Python 3, standard library only (tested with 3.13). Reads both Hexen II model formats:
IDPO version 6 (the base game, same layout as Quake) and RAPO version 50
(Portal of Praevus).

  python3 mdlskin.py extract PAK NAME OUT
      Copy one file, such as gfx/palette.lmp or models/barrel.mdl, out of a PAK.
  python3 mdlskin.py info MODEL.mdl
      Format, flags, skin size and the number of skins.
  python3 mdlskin.py export MODEL.mdl SKIN palette.lmp OUT.png
      Write one skin as an indexed PNG in the Hexen II palette.
  python3 mdlskin.py import MODEL.mdl SKIN palette.lmp IN.png OUT.mdl
      Convert a PNG of the same size to the palette and put it in a copy
      of the model. Every other byte of the model is kept.

An indexed PNG that still carries the Hexen II palette (as export writes
it) keeps its indices exactly. Any other PNG is converted: conversion picks
the nearest palette colour by RGB distance, never index 0
or 255: index 0 is the see-through colour of EF_HOLEY and EF_TRANSPARENT
models, and 255 is the palette's transparent entry. A pixel that already
holds an exact palette colour keeps that colour. Models whose translucency
is stored in the palette index (EF_TRANSPARENT, EF_SPECIAL_TRANS) accept only
an indexed PNG in the Hexen II palette, because nearest-colour conversion would
change their translucency.

Written for https://hexenwail.github.io/modding/models-and-skins/
"""
import struct
import sys
import zlib

FLAGS = ["ROCKET", "GRENADE", "GIB", "ROTATE", "TRACER", "ZOMGIB", "TRACER2", "TRACER3",
         "FIREBALL", "ICE", "MIP_MAP", "SPIT", "TRANSPARENT", "SPELL", "HOLEY",
         "SPECIAL_TRANS", "FACE_VIEW", "VORP_MISSILE", "SET_STAFF", "MAGICMISSILE",
         "BONESHARD", "SCARAB", "ACIDBALL", "BLOODSHOT"]
EF_TRANSPARENT, EF_SPECIAL_TRANS = 1 << 12, 1 << 15


def die(msg):
    sys.exit("mdlskin: " + msg)


def read_palette(path):
    data = open(path, "rb").read()
    if len(data) != 768:
        die(f"{path}: a palette is 768 bytes, this is {len(data)}")
    return [tuple(data[i:i + 3]) for i in range(0, 768, 3)]


def parse_mdl(data):
    """Header fields plus (offset, count) of every skin image in the file."""
    ident, version = data[:4], struct.unpack_from("<i", data, 4)[0]
    if (ident, version) == (b"IDPO", 6):
        pos = 84
    elif (ident, version) == (b"RAPO", 50):
        pos = 88  # one extra int: num_st_verts
    else:
        die(f"not a Hexen II model: {ident!r} version {version}")
    numskins, width, height = struct.unpack_from("<3i", data, 48)
    flags = struct.unpack_from("<i", data, 76)[0]
    size = width * height
    skins = []  # one entry per skin number: list of image offsets (more than one for a group)
    for _ in range(numskins):
        kind = struct.unpack_from("<i", data, pos)[0]
        pos += 4
        if kind == 0:
            skins.append([pos])
            pos += size
        else:
            n = struct.unpack_from("<i", data, pos)[0]
            pos += 4 + 4 * n  # count, then one interval per image
            skins.append([pos + i * size for i in range(n)])
            pos += n * size
    if pos > len(data):
        die("file is shorter than its skins")
    return dict(format=f"{ident.decode()} v{version}", width=width, height=height,
                flags=flags, skins=skins)


def png_chunk(kind, body):
    return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))


def write_png(path, width, height, pixels, palette):
    raw = b"".join(b"\0" + bytes(pixels[y * width:(y + 1) * width]) for y in range(height))
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(png_chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 3, 0, 0, 0)))
        f.write(png_chunk(b"PLTE", bytes(c for rgb in palette for c in rgb)))
        f.write(png_chunk(b"IDAT", zlib.compress(raw, 9)))
        f.write(png_chunk(b"IEND", b""))


def read_png(path):
    """8-bit, non-interlaced grey, RGB, indexed, grey+alpha or RGBA.

    Returns (w, h, [(r,g,b)], indices, plte); indices and plte only for indexed PNGs."""
    data = open(path, "rb").read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        die(f"{path} is not a PNG")
    pos, idat, plte = 8, b"", None
    while pos < len(data):
        n, kind = struct.unpack_from(">I4s", data, pos)
        body = data[pos + 8:pos + 8 + n]
        pos += 12 + n
        if kind == b"IHDR":
            w, h, depth, ctype, _, _, interlace = struct.unpack(">IIBBBBB", body)
        elif kind == b"PLTE":
            plte = [tuple(body[i:i + 3]) for i in range(0, len(body), 3)]
        elif kind == b"IDAT":
            idat += body
    if depth != 8 or interlace:
        die(f"{path}: save it as an 8-bit, non-interlaced PNG")
    bpp = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(ctype)
    if bpp is None:
        die(f"{path}: unsupported PNG colour type {ctype}")
    raw, stride, prev, rows, at = zlib.decompress(idat), w * bpp, bytearray(w * bpp), [], 0
    for _ in range(h):
        ftype, line = raw[at], bytearray(raw[at + 1:at + 1 + stride])
        at += 1 + stride
        for i in range(stride):
            a = line[i - bpp] if i >= bpp else 0
            b, c = prev[i], prev[i - bpp] if i >= bpp else 0
            if ftype == 1:
                line[i] = (line[i] + a) & 255
            elif ftype == 2:
                line[i] = (line[i] + b) & 255
            elif ftype == 3:
                line[i] = (line[i] + (a + b) // 2) & 255
            elif ftype == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append(line)
        prev = line
    out, indices = [], []
    for line in rows:
        for x in range(w):
            px = line[x * bpp:(x + 1) * bpp]
            if ctype == 3:
                out.append(plte[px[0]])
                indices.append(px[0])
            elif ctype in (0, 4):
                out.append((px[0],) * 3)
            else:
                out.append(tuple(px[:3]))
    return w, h, out, (indices if ctype == 3 else None), plte


def to_palette(rgb, palette):
    exact = {}
    for i in range(1, 255):  # first index wins on duplicate colours
        exact.setdefault(palette[i], i)
    cache, out = {}, bytearray()
    for c in rgb:
        if c not in cache:
            cache[c] = exact.get(c) or min(range(1, 255), key=lambda i: sum(
                (c[k] - palette[i][k]) ** 2 for k in range(3)))
        out.append(cache[c])
    return out


def skin_offsets(info, skin):
    if not 0 <= skin < len(info["skins"]):
        die(f"skin {skin} does not exist; this model has 0 to {len(info['skins']) - 1}")
    return info["skins"][skin]


def main(argv):
    if len(argv) < 2:
        die(__doc__)
    cmd, args = argv[1], argv[2:]
    if cmd == "extract" and len(args) == 3:
        data = open(args[0], "rb").read()
        if data[:4] != b"PACK":
            die(f"{args[0]} is not a PAK file")
        start, length = struct.unpack_from("<ii", data, 4)
        for i in range(start, start + length, 64):
            if data[i:i + 56].split(b"\0")[0].decode("latin-1").lower() == args[1].lower():
                off, n = struct.unpack_from("<ii", data, i + 56)
                open(args[2], "wb").write(data[off:off + n])
                print(f"wrote {args[2]} ({n} bytes)")
                break
        else:
            die(f"{args[0]} has no {args[1]}")
    elif cmd == "info" and len(args) == 1:
        info = parse_mdl(open(args[0], "rb").read())
        names = [n for i, n in enumerate(FLAGS) if info["flags"] >> i & 1] or ["none"]
        print(f"{args[0]}: {info['format']}, flags {info['flags']:#x} ({' '.join(names)})")
        print(f"skins: {len(info['skins'])} at {info['width']}x{info['height']}")
        for n, offs in enumerate(info["skins"]):
            if len(offs) > 1:
                print(f"  skin {n} is a group of {len(offs)} images")
    elif cmd == "export" and len(args) == 4:
        data = open(args[0], "rb").read()
        info, palette = parse_mdl(data), read_palette(args[2])
        off = skin_offsets(info, int(args[1]))[0]
        w, h = info["width"], info["height"]
        write_png(args[3], w, h, data[off:off + w * h], palette)
        print(f"wrote {args[3]} ({w}x{h})")
    elif cmd == "import" and len(args) == 5:
        data = bytearray(open(args[0], "rb").read())
        info, palette = parse_mdl(data), read_palette(args[2])
        offs = skin_offsets(info, int(args[1]))
        w, h, rgb, indices, plte = read_png(args[3])
        if (w, h) != (info["width"], info["height"]):
            die(f"{args[3]} is {w}x{h}; the model's skins are {info['width']}x{info['height']}")
        if indices is not None and plte[:256] == palette[:len(plte)]:
            pixels = bytearray(indices)  # still in the Hexen II palette: keep every index
            print("PNG uses the Hexen II palette: indices kept as they are")
        elif info["flags"] & (EF_TRANSPARENT | EF_SPECIAL_TRANS):
            die("this model keeps translucency in its palette indices; edit the exported "
                "PNG in an editor that keeps the palette, or converting would change it")
        else:
            pixels = to_palette(rgb, palette)
        for off in offs:
            data[off:off + w * h] = pixels
        open(args[4], "wb").write(data)
        print(f"wrote {args[4]}: skin {args[1]} replaced, {len(set(pixels))} palette colours used")
    else:
        die(__doc__)


if __name__ == "__main__":
    main(sys.argv)
