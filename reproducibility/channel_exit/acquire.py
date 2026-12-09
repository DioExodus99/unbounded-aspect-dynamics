"""Extract the first 1024 complete XTC frames per ion condition from the public ZIP64 archive."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from pathlib import Path
import struct
import time
from urllib.request import Request, urlopen
from zipfile import ZipFile
import zlib


URL = "https://zenodo.org/api/records/14979942/files/free_MD_amber.zip/content"
ARCHIVE_BYTES = 11706498173
FRAMES = 1024
SPECIES = {"Na": ("Na_100mV", "trj_part_0.3-0.8us.xtc"), "K": ("K_100mV", "trj_part_2.7-3.2us.xtc")}


class EndOfArchive(BytesIO):
    """Present only the ZIP central directory using its absolute file offsets."""
    def __init__(self, tail):
        super().__init__(tail)
        self.base = ARCHIVE_BYTES - len(tail)

    def seek(self, offset, whence=0):
        return self.base + super().seek(offset-self.base if whence==0 else offset, whence)

    def tell(self):
        return self.base + super().tell()


def section(start, end):
    query = f"?range={start}-{end}"
    for attempt in range(4):
        try:
            request = Request(URL+query, headers={"Range":f"bytes={start}-{end}", "Accept-Encoding":"identity"})
            with urlopen(request, timeout=75) as response:
                if response.headers.get("Content-Range") != f"bytes {start}-{end}/{ARCHIVE_BYTES}":
                    raise IOError("The archive server did not return the requested range")
                data=response.read()
            if len(data) != end-start+1:
                raise IOError("Incomplete archive range")
            return data
        except OSError:
            if attempt==3: raise
            time.sleep(2**attempt)


def data_start(info):
    header = section(info.header_offset,info.header_offset+127)
    if not header.startswith(b"PK\x03\x04") or info.compress_type!=8:
        raise ValueError("Archive layout changed")
    name,extra=struct.unpack_from("<HH",header,26)
    return info.header_offset+30+name+extra


def prefix(path, info, count, pool):
    start=data_start(info)
    offset=0
    decoder=zlib.decompressobj(-15)
    carry=bytearray()
    frames=0
    chunk=8*1024*1024
    temp=path.with_suffix(".partial")
    with temp.open("wb") as output:
        while frames<count:
            spans=[(start+i,min(start+i+chunk-1,start+info.compress_size-1))
                   for i in range(offset,min(offset+4*chunk, info.compress_size),chunk)]
            if not spans:raise ValueError("Archive ended before requested frames")
            for compressed in pool.map(lambda s: section(*s),spans):
                carry.extend(decoder.decompress(compressed))
                cursor=0
                while frames<count and len(carry)-cursor>=92:
                    magic,n=struct.unpack_from(">ii",carry,cursor)
                    if magic!=1995 or n<10:raise ValueError("Unexpected XTC header")
                    payload=struct.unpack_from(">i",carry,cursor+88)[0]
                    end=cursor+92+4*((payload+3)//4)
                    if end>len(carry):break
                    output.write(memoryview(carry)[cursor:end]);cursor=end;frames+=1
                del carry[:cursor]
                if frames==count:break
            offset+=sum(b-a+1 for a,b in spans)
    temp.replace(path)


def acquire(out,count=FRAMES):
    out.mkdir(parents=True,exist_ok=True)
    tail=section(ARCHIVE_BYTES-20000,ARCHIVE_BYTES-1)
    with ZipFile(EndOfArchive(tail)) as archive, ThreadPoolExecutor(max_workers=8) as downloads:
        def species_files(item):
            label,(folder,traj)=item
            base=f"free_MD_amber/{folder}/"
            info=archive.getinfo(base+"init.gro");start=data_start(info)
            data=zlib.decompress(section(start,start+info.compress_size-1),-15)
            if len(data)!=info.file_size or zlib.crc32(data)!=info.CRC:raise IOError("Invalid GRO checksum")
            (out/(label+".gro")).write_bytes(data)
            prefix(out/(label+".xtc"),archive.getinfo(base+traj),count,downloads)
            print(f"{label}: {count} complete frames",flush=True)
        with ThreadPoolExecutor(max_workers=2) as systems:list(systems.map(species_files,SPECIES.items()))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=Path)
    acquire(parser.parse_args().out)
