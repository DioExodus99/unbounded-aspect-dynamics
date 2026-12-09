"""Lossless storage for the pinned, fixed-schema salt-water trajectory."""
import argparse
import hashlib
import json
import lzma
from pathlib import Path
import struct

MAGIC = b"UADcols1"
EXPECTED = "9e1ef8933d4b10c81c9624e457cbc28ef331f91abd7c702d8c5fcd6e36201cab"


def pack_columns(raw):
    lines = raw.splitlines()
    # This format stores each atom row at its original position in each frame.
    count = int(lines[3])
    header_lines = 9
    length = header_lines + count
    nframes, remainder = divmod(len(lines), length)
    if remainder:
        raise ValueError("Unequal frame lengths")
    headers = []
    tables = []
    for start in range(0, len(lines), length):
        block = lines[start:start+length]
        if block[0] != b"ITEM: TIMESTEP" or int(block[3]) != count:
            raise ValueError("Unexpected frame layout")
        headers.extend(block[:header_lines])
        tokens = [row.split(b" ") for row in block[header_lines:]]
        tables.append(tokens)
    cols = len(tokens[0])
    payload = [b"\n".join(headers)]
    for c in range(cols):
        payload.append(b"\n".join(tables[t][i][c] for i in range(count) for t in range(nframes)))
    sizes = struct.pack(f">{len(payload)}I", *(len(block) for block in payload))
    return MAGIC + struct.pack(">4I", nframes, count, header_lines, cols) + sizes + b"".join(payload)


def unpack_columns(payload):
    if not payload.startswith(MAGIC):
        raise ValueError("Wrong codec signature")
    start = len(MAGIC)
    frames, count, header, cols = struct.unpack_from(">4I", payload, start)
    start += 16
    sizes = struct.unpack_from(f">{cols+1}I", payload, start)
    start += 4*(cols+1)
    blocks = []
    for size in sizes:
        blocks.append(payload[start:start+size].split(b"\n"))
        start += size
    if start != len(payload) or len(blocks[0]) != frames*header or any(len(b) != frames*count for b in blocks[1:]):
        raise ValueError("Invalid payload dimensions")
    lines = []
    for t in range(frames):
        lines.extend(blocks[0][t*header:(t+1)*header])
        for i in range(count):
            lines.append(b" ".join(col[i*frames+t] for col in blocks[1:]))
    return b"\n".join(lines) + b"\n"


def decode(path):
    data = lzma.decompress(path.read_bytes())
    if data.startswith(MAGIC):
        data = unpack_columns(data)
    if hashlib.sha256(data).hexdigest() != EXPECTED:
        raise ValueError("Reconstructed trajectory differs from the pinned source")
    return data


def benchmark(source, out):
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED:
        raise ValueError("Expected the pinned source trajectory")
    plain = lzma.compress(raw, preset=6)
    columns = lzma.compress(pack_columns(raw), preset=6)
    assert lzma.decompress(plain) == raw and unpack_columns(lzma.decompress(columns)) == raw
    out.mkdir(parents=True, exist_ok=True)
    codec, archive = min([("raw_xz", plain), ("columns_xz", columns)], key=lambda item:len(item[1]))
    archive_path = out/"trajectory.uad.xz"
    archive_path.write_bytes(archive)
    assert decode(archive_path) == raw
    result = dict(original_bytes=len(raw), raw_xz_bytes=len(plain), column_xz_bytes=len(columns),
                  published_codec=codec, published_bytes=len(archive), fraction_saved=1-len(archive)/len(raw),
                  original_and_decoded_sha256=EXPECTED, archive_sha256=hashlib.sha256(archive).hexdigest())
    (out/"compression.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["pack","unpack"])
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    if args.operation == "pack":
        benchmark(args.source,args.destination)
    else:
        args.destination.write_bytes(decode(args.source))
