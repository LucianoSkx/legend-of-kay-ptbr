import struct, mmap

def repack_pak(orig_path, out_path, replacements, pak_obj):
    # replacements: dict name -> new raw bytes (compressed file blob)
    m = pak_obj.m
    names_start = pak_obj.names_start; footer_start = pak_obj.footer_start
    pairs = pak_obj.pairs
    name_map = pak_obj.name_map
    out = open(out_path, "wb")
    # header placeholder (32 bytes), filled at end with footer offset
    out.write(b"\x00" * 32)
    new_pairs = []
    for i, (h, v) in enumerate(pairs):
        nm = name_map.get(h)
        pos = out.tell()
        assert pos % 16 == 0, (nm, pos)
        new_pairs.append([h, pos // 16])
        if nm is not None and nm in replacements:
            blob = replacements[nm]
            out.write(blob)
            pad = (-len(blob)) % 16
            if pad: out.write(b"\x00" * pad)
        elif nm is not None:
            o, e = pak_obj.file_off[nm]
            out.write(m[o:e])
        else:
            # sentinel: name-table pseudo entry; written later, mark position
            pass
    # name table pseudo-file: u64 size + entries (verbatim from orig)
    nt_pos = out.tell()
    assert nt_pos % 16 == 0
    nt_entries = m[names_start:footer_start]
    nt_size = len(nt_entries) + 8
    out.write(struct.pack("<Q", nt_size))
    out.write(nt_entries)
    footer_pos = out.tell()
    # sentinel offset in pairs must point at nt_pos
    # (pairs order is physical; sentinel is last)
    sentinel_idx = None
    for i, (h, v) in enumerate(pairs):
        if h not in name_map:
            sentinel_idx = i
    assert sentinel_idx is not None
    new_pairs[sentinel_idx][1] = nt_pos // 16
    out.write(struct.pack("<I", len(new_pairs)))
    for h, v in new_pairs:
        out.write(struct.pack("<II", h, v))
    # header: copy orig header, patch u64 footer offset at 16
    out.seek(0)
    hdr = bytearray(pak_obj.header)
    struct.pack_into("<Q", hdr, 16, footer_pos)
    out.write(bytes(hdr))
    out.close()
    return {"footer_pos": footer_pos, "nt_pos": nt_pos}
