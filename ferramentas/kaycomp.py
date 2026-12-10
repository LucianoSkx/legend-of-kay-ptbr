import struct

class BitWriter:
    def __init__(self):
        self.out = bytearray()
        self.flag_pos = -1
        self.flag = 0
        self.nbits = 0
    def bit(self, b):
        if self.nbits == 0:
            self.flag_pos = len(self.out)
            self.out.append(0)
            self.flag = 0
        self.flag = (self.flag << 1) | b
        self.nbits += 1
        if self.nbits == 8:
            self.out[self.flag_pos] = self.flag
            self.nbits = 0
            self.flag_pos = -1
    def rawbyte(self, b):
        self.out.append(b)
    def gamma(self, v):
        assert v >= 2, v
        bits = bin(v)[3:]
        for i, ch in enumerate(bits):
            self.bit(int(ch))
            self.bit(1 if i < len(bits)-1 else 0)
    def flush(self):
        if self.nbits:
            self.flag <<= (8 - self.nbits)
            self.out[self.flag_pos] = self.flag
            self.nbits = 0
            self.flag_pos = -1

def compress_chunk(data):
    bw = BitWriter()
    n = len(data)
    bw.rawbyte(data[0])
    table = {}
    def reg(p):
        if p + 3 <= n:
            table.setdefault(bytes(data[p:p+3]), []).append(p)
    reg(0)
    i = 1
    prev_long = False
    last_off = 0
    while i < n:
        best_len = 0; best_off = 0
        if i + 3 <= n:
            cand = table.get(bytes(data[i:i+3]), [])
            for p in reversed(cand[-64:]):
                off = i - p
                if off < 1: continue
                ln = 3
                while i + ln < n and data[p+ln] == data[i+ln]:
                    ln += 1
                if ln > best_len:
                    best_len = ln; best_off = off
                if best_len >= 128: break
        if best_len < 2 and i + 2 <= n:
            for p in range(i-1, max(-1, i-128), -1):
                if data[p:p+2] == data[i:i+2]:
                    best_len = 2; best_off = i - p; break
        if best_len >= 4:
            off = best_off; ln = best_len
            bw.bit(1); bw.bit(0)
            if prev_long:
                bw.gamma((off >> 8) + 2); bw.rawbyte(off & 0xFF)
                adj = (off > 31999) + (off > 0x4FF) + (2 if off < 0x80 else 0)
                g2 = ln - adj
                if g2 < 2: g2 = 2
                bw.gamma(g2)
            else:
                bw.gamma((off >> 8) + 3); bw.rawbyte(off & 0xFF)
                adj = (off > 31999) + (off > 0x4FF) + (2 if off < 0x80 else 0)
                g2 = ln - adj
                if g2 < 2: g2 = 2
                bw.gamma(g2)
            prev_long = True; last_off = off
            for p in range(i, min(i+ln, n)): reg(p)
            i += ln
        elif best_len >= 2 and best_off < 128:
            bw.bit(1); bw.bit(1); bw.bit(0); bw.rawbyte((best_off << 1) | (best_len - 2))
            prev_long = True; last_off = best_off
            for p in range(i, min(i+best_len, n)): reg(p)
            i += best_len
        else:
            bw.bit(0); bw.rawbyte(data[i])
            prev_long = False
            reg(i); i += 1
    bw.bit(1); bw.bit(1); bw.bit(0); bw.rawbyte(0)
    bw.flush()
    return bytes(bw.out)

def compress_file(data):
    chunks = [data[i:i+4096] for i in range(0, len(data), 4096)] or [b"\x00"]
    comp = [compress_chunk(c) for c in chunks]
    hdr = struct.pack("<II", len(data), len(comp)) + b"".join(struct.pack("<I", len(c)) for c in comp)
    return hdr + b"".join(comp)
