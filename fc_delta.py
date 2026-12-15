"""Lossless transfer for the self-contained FIGHT CAMP HTML. Python >=3.8, offline.

Pack needs only this script and the source. To unpack, also supply index.html
from 70Seven/fight-camp at BASE_COMMIT. No HTML is ever executed.
"""
import argparse
import base64
import hashlib
import json
import lzma
from pathlib import Path
import re
import zlib

BASE_COMMIT = "7a2cce6644851d75c7765fcbbaec859ce60a6d8b"
BASE_SHA = "1a5b404cba4e3a5ba2d27eb087229ed40f06bae060acbee7360df4e53f1a175e"
BLOCKS = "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"
LIMIT = 32 * 1024 * 1024
PART = 12000

def digest(b):
    return hashlib.sha256(b).hexdigest()

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def read(path, cap=LIMIT):
    check(0 < path.stat().st_size <= cap, "Unexpected size: "+path.name)
    return path.read_bytes()

def ranges(data):
    # A single added line must not shift every later block. Freeze the long
    # base64 runs and use independent line-based boundaries for the rest.
    start = 0
    for m in re.finditer(rb'[a-zA-Z0-9+/=]{1024,}|\n', data):
        if m.end()-m.start()>1:
            if m.start()>start:
                yield start,m.start()
            yield m.start(),m.end()
            start=m.end()
        elif m.end()-start>=2048 and zlib.crc32(data[max(start,data.rfind(b"\n",start,m.start())+1):m.start()])%13==0:
            yield start,m.end()
            start=m.end()
    if start<len(data):
        yield start,len(data)

def dictionary():
    return json.loads(zlib.decompress(base64.b64decode(BLOCKS)))

def pack(raw, directory):
    check(b'FIGHT CAMP' in raw and b'</html>' in raw.lower(), 'Expected a complete FIGHT CAMP HTML file')
    refs=dictionary()
    records=[]
    literal=bytearray()
    reused=0
    for a,b in ranges(raw):
        data=raw[a:b]
        ref=refs.get(digest(data)[:24])
        if ref is not None:
            if records and records[-1][0]>=0 and records[-1][0]+records[-1][1]==ref:
                records[-1][1]+=len(data)
            else:
                records.append([ref,len(data)])
            reused+=len(data)
        else:
            records.append([-1,len(data)])
            literal.extend(data)
    payload=json.dumps(records,separators=(',',':')).encode()+b'\n'+literal
    binary=lzma.compress(payload,preset=6)
    encoded=base64.b64encode(binary)
    parts=[encoded[i:i+PART] for i in range(0,len(encoded),PART)]
    meta=dict(format='fight-camp-delta-v1',base_commit=BASE_COMMIT,base_sha256=BASE_SHA,
              size=len(raw),sha256=digest(raw),literal_size=len(literal),reused=reused,
              delta_sha256=digest(binary),parts=[digest(p) for p in parts])
    directory.mkdir(parents=True,exist_ok=False)
    for j,part in enumerate(parts):
        (directory/('%04d.b64'%j)).write_bytes(part)
    (directory/'manifest.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='ascii')
    print('HTML',len(raw),digest(raw),'reused',reused,'delta bytes',len(binary),'base64 bytes',len(encoded),'parts',len(parts))

def unpack(base,directory):
    meta=json.loads(read(directory/'manifest.json',2*1024*1024))
    check(meta['format']=='fight-camp-delta-v1' and meta['base_commit']==BASE_COMMIT,'Version mismatch')
    check(digest(base)==BASE_SHA==meta['base_sha256'],'Incorrect base HTML')
    size=meta['size']
    check(type(size) is int and 0<size<=LIMIT and 0<len(meta['parts'])<=4096,'Invalid manifest')
    buf=bytearray()
    for i,sha in enumerate(meta['parts']):
        name='%04d.b64'%i
        p=b''.join(read(directory/name,PART*2).split())
        check(digest(p)==sha,'Corrupt part: '+name)
        buf.extend(p)
    raw=base64.b64decode(buf,validate=True)
    check(digest(raw)==meta['delta_sha256'],'Compressed data mismatch')
    dec=lzma.LZMADecompressor(memlimit=96<<20)
    plain=dec.decompress(raw,max_length=LIMIT+(2<<20))
    check(dec.eof and not dec.unused_data,'Invalid compressed data')
    hdr,extra=plain.split(b'\n',1)
    check(len(hdr)<=2<<20 and len(extra)==meta['literal_size'],'Unexpected data length')
    output=bytearray()
    off=0
    for start,n in json.loads(hdr):
        check(type(start) is int and type(n) is int and n>0 and len(output)+n<=size,'Invalid block')
        if start==-1:
            check(off+n<=len(extra),'Missing new data')
            output.extend(extra[off:off+n])
            off+=n
        else:
            check(0<=start and start+n<=len(base),'Bad reference')
            output.extend(base[start:start+n])
    check(off==len(extra) and len(output)==size and digest(output)==meta['sha256'],'Output mismatch')
    return bytes(output)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='cmd',required=True)
    put=sub.add_parser('pack')
    put.add_argument('html',type=Path)
    put.add_argument('directory',type=Path)
    get=sub.add_parser('unpack')
    get.add_argument('base',type=Path)
    get.add_argument('directory',type=Path)
    get.add_argument('out',type=Path)
    args=parser.parse_args()
    if args.cmd=='pack':
        pack(read(args.html),args.directory)
    else:
        raw=unpack(read(args.base),args.directory)
        with args.out.open('xb') as f:
            f.write(raw)
        print('Restored',len(raw),digest(raw))

if __name__=='__main__':
    main()
