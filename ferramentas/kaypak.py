import mmap, struct

PAK = "/mnt/GAMES/SteamLibrary/steamapps/common/Legend of Kay Anniversary/313810/313810_0.pak"

class BitReader:
    def __init__(self, src):
        self.src = src; self.pos = 0; self.flag = 0; self.bits = 0
    def getbit(self):
        need = (self.bits == 0)
        self.bits -= 1
        if need:
            self.flag = self.src[self.pos]; self.pos += 1; self.bits = 7
        bit = (self.flag >> 7) & 1
        self.flag = (self.flag * 2) & 0xFFFF
        return bit
    def getbyte(self):
        b = self.src[self.pos]; self.pos += 1; return b
    def gamma(self):
        val = 1
        while True:
            val = self.getbit() + val * 2
            if self.getbit() == 0:
                break
        return val

def decompress_chunk(src, expected=None):
    br = BitReader(src)
    out = bytearray()
    out.append(br.getbyte())
    offset = 0; prev_long = False
    while True:
        if expected is not None and len(out) >= expected:
            break
        if br.getbit() == 0:
            out.append(br.getbyte()); prev_long = False
        else:
            if br.getbit() == 0:
                ln = br.gamma()
                if prev_long:
                    b = br.getbyte(); offset = b + (ln - 2) * 0x100
                    ln = br.gamma()
                    if offset > 31999: ln += 1
                    if offset > 0x4FF: ln += 1
                    if offset < 0x80: ln += 2
                    sp = len(out) - offset
                    for k in range(ln): out.append(out[sp+k])
                else:
                    if ln != 2:
                        b = br.getbyte(); offset = b + (ln - 3) * 0x100
                        ln = br.gamma()
                        if offset > 31999: ln += 1
                        if offset > 0x4FF: ln += 1
                        if offset < 0x80: ln += 2
                        sp = len(out) - offset
                        for k in range(ln): out.append(out[sp+k])
                    else:
                        ln = br.gamma()
                        if ln != 0:
                            sp = len(out) - offset
                            for k in range(ln): out.append(out[sp+k])
                prev_long = True
            else:
                if br.getbit() == 1:
                    off4 = 0
                    for _ in range(4):
                        off4 = br.getbit() + off4 * 2
                    out.append(out[len(out)-off4] if off4 else 0)
                    prev_long = False
                else:
                    b = br.getbyte(); offset = b >> 1; ln = (b & 1) + 2
                    if offset == 0:
                        break
                    sp = len(out) - offset
                    for k in range(ln): out.append(out[sp+k])
                    prev_long = True
    return bytes(out)

class Pak:
    def __init__(self, path=PAK):
        self.f = open(path, "rb")
        self.m = mmap.mmap(self.f.fileno(), 0, access=mmap.ACCESS_READ)
        self.header = self.m[:0x20]
        # footer at end: last entry ends at EOF; find name table by scanning footer count
        # name table located via known parse: walk backward not needed; footer is last 4+518*8 bytes for this pak,
        # but generally: footer count u32 n, then n*(hash,off>>4). Name table ends where footer starts.
        self._parse_footer_names()
    def _parse_footer_names(self):
        m = self.m; sz = len(m)
        # try to find footer start: it is right after name table; name table start unknown a priori.
        # We know for 313810_0.pak: names at 0x101983488..0x101987850, footer after. Derive by searching sentinel:
        # footer last pair value*16 == name table start area. Instead brute: footer start = sz - (4+n*8) for n in plausible range, validate.
        for n in range(1, 5000):
            fstart = sz - (4 + n*8)
            if fstart < 0: break
            cnt, = struct.unpack_from("<I", m, fstart)
            if cnt != n: continue
            pairs = [struct.unpack_from("<II", m, fstart+4+i*8) for i in range(n)]
            vals = [v for h, v in pairs]
            if all(vals[i] < vals[i+1] for i in range(n-1)) and vals[0] < 1000:
                self.footer_start = fstart; self.pairs = pairs; break
        else:
            raise ValueError("footer not found")
        # name table ends at footer_start; find its start by walking backward from a known name anchor is messy;
        # instead walk: names are sorted by hash; table start = sentinel offset*16 + 8 (observed). Use pairs[-1] value.
        # More robust: scan backward from footer_start using entry format [u32 hash][u32 len][name], repeatedly:
        end = self.footer_start
        # find start of last entry: search backward for entry whose end == end
        entries = []
        cur_end = end
        # collect by trying lengths
        while True:
            found = None
            for ln in range(4, 200):
                p = cur_end - 8 - ln
                if p < 0: break
                h, l2 = struct.unpack_from("<II", m, p)
                if l2 != ln: continue
                nm = m[p+8:p+8+ln]
                if not all(32 <= c < 127 for c in nm): continue
                if b"." not in nm: continue
                found = (p, h, nm.decode()); break
            if not found:
                break
            entries.append(found); cur_end = found[0]
        entries.reverse()
        self.names_start = cur_end
        self.name_map = {h: nm for _, h, nm in entries}
        self.name_entries = entries
        self.pairs_by_name = {}
        for i, (h, v) in enumerate(self.pairs):
            nm = self.name_map.get(h)
            if nm: self.pairs_by_name[nm] = (v, self.pairs[i+1][0] if False else None)
        # offsets: value is byteoffset>>4, in pairs order (physical order), next pair gives end
        self.file_off = {}
        for i, (h, v) in enumerate(self.pairs):
            nm = self.name_map.get(h)
            nxt = self.pairs[i+1][1] if i+1 < len(self.pairs) else self.names_start // 16
            if nm:
                self.file_off[nm] = (v*16, nxt*16)
    def list_names(self):
        return sorted(self.name_map.values())
    def get_raw(self, name):
        o, e = self.file_off[name]
        return self.m[o:e]
    def get_file(self, name):
        raw = self.get_raw(name)
        usize, nch = struct.unpack_from("<II", raw, 0)
        sizes = struct.unpack_from(f"<{nch}I", raw, 8)
        pos = 8+4*nch; out = bytearray()
        for cs in sizes:
            chunk = raw[pos:pos+cs]; pos += cs
            exp = min(4096, usize-len(out))
            out += decompress_chunk(bytes(chunk), exp)
        assert len(out) == usize, (name, len(out), usize)
        return bytes(out)
