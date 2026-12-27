#!/usr/bin/env python3
"""Puts a new kernel and new device trees into an existing Samsung boot image. Everything else (ramdisk, command line,
end mark) is taken from that image, for example the BOOT backup of the same phone.
usage: snowrom_mkboot.py old_boot.img Image dtb.img new_boot.img"""
import struct, sys, hashlib
old, kernel, dtb, new = sys.argv[1:5]
b = open(old, 'rb').read(); k = open(kernel, 'rb').read(); t = open(dtb, 'rb').read()
assert b[:8] == b'ANDROID!', 'not a boot image'
ks, ka, rs, ra, ss, sa, ta, page, ds = struct.unpack_from('<9I', b, 8)
up = lambda n: (n + page - 1) // page * page
r = page + up(ks); s = r + up(rs); d = s + up(ss); end = d + up(ds)
ramdisk = b[r:r + rs]; second = b[s:s + ss]; tail = b[end:]
tail = tail[:16] if tail.startswith(b'SEANDROIDENFORCE') else b''
h = bytearray(b[:page]); struct.pack_into('<I', h, 8, len(k)); struct.pack_into('<I', h, 40, len(t))
sha = hashlib.sha1()
for x in (k, ramdisk, second, t):
    if x is not t or t: sha.update(x); sha.update(struct.pack('<I', len(x)))
h[576:596] = sha.digest()
pad = lambda x: x + b'\0' * (up(len(x)) - len(x))
open(new, 'wb').write(bytes(h) + pad(k) + pad(ramdisk) + pad(second) + pad(t) + tail)
print('wrote', new)
