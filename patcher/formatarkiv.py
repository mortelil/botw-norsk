from pathlib import Path
import struct, subprocess, json, sys, re
from collections import Counter
def u(d,i):return struct.unpack_from('<I',d,i)[0]
def put(d,i,n):struct.pack_into('<I',d,i,n)
def sarc(d):
    assert d[:4]==b'SARC'
    start=u(d,12)
    count=int.from_bytes(d[26:28],'little')
    for i in range(32,32+count*16,16):
        k=40+count*16+(u(d,i+4)&0xffffff)*4
        yield d[k:d.index(b'\0',k)].decode(),d[start+u(d,i+8):start+u(d,i+12)]
def unzip(d):
    assert d[:4]==b'Yaz0'
    n=int.from_bytes(d[4:8],'big')
    out=bytearray()
    i=16
    while len(out)<n:
        flags=d[i]; i+=1
        for bit in range(7,-1,-1):
            if flags>>bit&1:
                out.append(d[i]);i+=1
            else:
                a,b=d[i:i+2];i+=2
                dist=(a%16)*256+b+1
                size=(a>>4)+2
                if size==2:size=d[i]+18;i+=1
                out.extend((out[-dist:]*(1+size//dist))[:size])
            if len(out)>=n:break
    return bytes(out)
def sections(d):
    i=32
    for _ in range(d[14]):
        yield d[i:i+4],(i,d[i+16:i+16+u(d,i+4)])
        i=(i+31+u(d,i+4))&~15
def read(d):
    s=dict(sections(d))
    t=s[b'TXT2'][1]
    labels=[None]*u(t,0)
    l=s[b'LBL1'][1]
    for i in range(4,4+8*u(l,0),8):
        p=u(l,i+4)
        for _ in range(u(l,i)):
            n=l[p];p+=1
            idx=u(l,p+n)
            assert labels[idx] is None
            labels[idx]=l[p:p+n].decode();p+=n+4
    offsets=[u(t,4*i+4) for i in range(len(labels))]+[len(t)]
    assert len(set(labels))==len(labels) and None not in labels
    return {k:t[a:b] for k,a,b in zip(labels,offsets,offsets[1:])}
def split(raw):
    codes=[]
    chunks=[]
    i=start=0
    while i<len(raw)-2:
        c=int.from_bytes(raw[i:i+2],'little')
        if c in (14,15,0):
            chunks.append(raw[start:i].decode('utf-16-le'))
            end=i+({15:6,0:2}.get(c,8+int.from_bytes(raw[i+6:i+8],'little')))
            codes.append(raw[i:end])
            chunks.append(f'⟦{len(codes)}⟧')
            start=i=end
        else:i+=2
    chunks.append(raw[start:-2].decode('utf-16-le'))
    return ''.join(chunks),codes
def local_code(code):return code
def encode(text,codes):
    parts=re.split(r'(⟦\d+⟧)',text)
    if parts[1::2]!=[f'⟦{i+1}⟧' for i in range(len(codes))] or any(re.search('[⟦⟧\x00\x0e\x0f]',x) for x in parts[::2]):
        raise ValueError('Ugyldige kontrollkoder')
    return b''.join(x.encode('utf-16-le')+c for x,c in zip(parts[::2],codes+[b'\0\0']))
def compress(d):
    out=bytearray(b'Yaz0'+len(d).to_bytes(4,'big')+bytes(8))
    i=0
    while i<len(d):
        flag=len(out)
        out.append(0)
        for bit in range(7,-1,-1):
            if i>=len(d):break
            pos=d.rfind(d[i:i+3],max(i-4096,0),i) if i+3<=len(d) else -1
            if pos<0:
                out[flag]|=1<<bit
                out.append(d[i]);i+=1
                continue
            n=3
            while n<273 and i+n<len(d) and d[pos+n]==d[i+n]:n+=1
            dist=i-pos-1
            out.extend([(0 if n>=18 else (n-2)<<4)|(dist>>8),dist&255])
            if n>=18:out.append(n-18)
            i+=n
    return bytes(out)
def repack(d,files):
    start=u(d,12)
    out=bytearray(d[:start])
    for index,(name,_) in enumerate(sarc(d)):
        i=32+16*index
        put(out,i+8,len(out)-start)
        out.extend(files[name])
        put(out,i+12,len(out)-start)
    put(out,8,len(out))
    return bytes(out)
def message(d,values):
    i,_=dict(sections(d))[b'TXT2']
    out=bytearray(d[:i+16])
    t=bytearray(4+4*len(values))
    put(t,0,len(values))
    for j,v in enumerate(values):
        put(t,4+j*4,len(t))
        t.extend(v)
    put(out,i+4,len(t))
    out.extend(t)
    out.extend(b'\xab'*(-len(out)%16))
    put(out,18,len(out))
    return bytes(out)
def unique(pairs):
    if len(dict(pairs))!=len(pairs):raise ValueError('Duplikat i JSON')
    return dict(pairs)
