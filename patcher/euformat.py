"""Lossless SARC/MSBT editing in either byte order for the EUen builder."""
import re
import struct


class Format:
    def __init__(self, endian):
        if endian not in ('little', 'big'):
            raise ValueError('Unknown byte order')
        self.endian = endian
        self.prefix = '<' if endian == 'little' else '>'
        self.codec = 'utf-16-le' if endian == 'little' else 'utf-16-be'
        self.bom = b'\xff\xfe' if endian == 'little' else b'\xfe\xff'

    def u(self, data, offset):
        return struct.unpack_from(self.prefix + 'I', data, offset)[0]

    def put(self, data, offset, value):
        struct.pack_into(self.prefix + 'I', data, offset, value)

    def sarc(self, data):
        if data[:4] != b'SARC' or data[6:8] != self.bom:
            raise ValueError('Wrong SARC byte order or signature')
        start = self.u(data, 12)
        count = int.from_bytes(data[26:28], self.endian)
        result = {}
        for offset in range(32, 32 + count * 16, 16):
            name_offset = 40 + count * 16 + (self.u(data, offset + 4) & 0xffffff) * 4
            name = data[name_offset:data.index(b'\0', name_offset)].decode('utf8')
            a, b = start + self.u(data, offset + 8), start + self.u(data, offset + 12)
            if name in result or not start <= a <= b <= len(data):
                raise ValueError('Invalid SARC entry')
            result[name] = data[a:b]
        return result

    def sections(self, data):
        if data[:8] != b'MsgStdBn' or data[8:10] != self.bom or data[12] != 1:
            raise ValueError('Expected UTF-16 MSBT with matching byte order')
        if self.u(data, 18) != len(data):
            raise ValueError('MSBT size mismatch')
        pos = 32
        for _ in range(int.from_bytes(data[14:16], self.endian)):
            size = self.u(data, pos + 4)
            if pos + 16 + size > len(data):
                raise ValueError('Truncated MSBT section')
            yield data[pos:pos + 4], pos, data[pos + 16:pos + 16 + size]
            pos = (pos + 16 + size + 15) & ~15

    def read(self, data):
        sections = {name: raw for name, _, raw in self.sections(data)}
        t, labels_data = sections[b'TXT2'], sections[b'LBL1']
        labels = [None] * self.u(t, 0)
        for i in range(4, 4 + 8 * self.u(labels_data, 0), 8):
            pos = self.u(labels_data, i + 4)
            for _ in range(self.u(labels_data, i)):
                size = labels_data[pos]
                pos += 1
                idx = self.u(labels_data, pos + size)
                if labels[idx] is not None:
                    raise ValueError('Duplicate MSBT label index')
                labels[idx] = labels_data[pos:pos + size].decode('utf8')
                pos += size + 4
        offsets = [self.u(t, 4 + 4 * i) for i in range(len(labels))] + [len(t)]
        if None in labels or len(set(labels)) != len(labels) or offsets != sorted(offsets):
            raise ValueError('Invalid MSBT labels/offsets')
        return dict(zip(labels, (t[a:b] for a, b in zip(offsets, offsets[1:]))))

    def split(self, raw):
        if raw[-2:] != b'\0\0':
            raise ValueError('Missing string terminator')
        codes, chunks = [], []
        i = start = 0
        while i < len(raw) - 2:
            c = int.from_bytes(raw[i:i + 2], self.endian)
            if c in (0, 14, 15):
                chunks.append(raw[start:i].decode(self.codec))
                size = 8 + int.from_bytes(raw[i + 6:i + 8], self.endian) if c == 14 else {0: 2, 15: 6}[c]
                if i + size > len(raw) - 2:
                    raise ValueError('Control code exceeds string')
                codes.append(raw[i:i + size])
                chunks.append(f'⟦{len(codes)}⟧')
                i += size
                start = i
            else:
                i += 2
        chunks.append(raw[start:-2].decode(self.codec))
        return ''.join(chunks), codes

    def encode(self, text, codes):
        parts = re.split(r'(⟦\d+⟧)', text)
        if parts[1::2] != [f'⟦{i + 1}⟧' for i in range(len(codes))] or any(re.search('[⟦⟧\x00\x0e\x0f]', s) for s in parts[::2]):
            raise ValueError('Control code sequence mismatch')
        return b''.join(s.encode(self.codec) + code for s, code in zip(parts[::2], codes + [b'\0\0']))

    def message(self, data, values):
        values = list(values)
        txt = bytearray(4 + 4 * len(values))
        self.put(txt, 0, len(values))
        for i, value in enumerate(values):
            self.put(txt, 4 + i * 4, len(txt))
            txt.extend(value)
        # Preserve every non-text section, including sections after TXT2.
        out = bytearray(data[:32])
        for name, pos, raw in self.sections(data):
            raw = txt if name == b'TXT2' else raw
            header = bytearray(data[pos:pos + 16])
            self.put(header, 4, len(raw))
            out.extend(header)
            out.extend(raw)
            out.extend(b'\xab' * (-len(out) % 16))
        self.put(out, 18, len(out))
        return bytes(out)

    def repack(self, data, files):
        original = self.sarc(data)
        if original.keys() != files.keys():
            raise ValueError('SARC entries changed')
        start = self.u(data, 12)
        out = bytearray(data[:start])
        for index, name in enumerate(original):
            # MSBT/Yaz0 entries in these archives require four-byte alignment.
            out.extend(bytes(-len(out) % 4))
            offset = 32 + 16 * index
            self.put(out, offset + 8, len(out) - start)
            out.extend(files[name])
            self.put(out, offset + 12, len(out) - start)
        self.put(out, 8, len(out))
        return bytes(out)
