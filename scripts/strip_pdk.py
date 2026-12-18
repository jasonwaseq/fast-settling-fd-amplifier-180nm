"""Prepare an ADE-exported Spectre netlist for sharing.

Usage:  python strip_pdk.py input.scs output.scs

- Replaces every foundry model include with one comment (the TSMC 180 nm PDK is under NDA).
- Removes absolute paths to the simulation server.
- Removes the ADE header comments that name the local Cadence library.
The circuit itself (devices, sizes, sources, analyses) is unchanged.
"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
out, dropped = [], 0
for line in open(src):
    if re.match(r'\s*include\s+".*(models|PDK|pdk|tsmc).*"', line):
        dropped += 1
        if dropped == 1:
            out.append('// Device models: TSMC 180 nm CMOS PDK, typical corner -- not included (NDA).\n')
            out.append('// Model names: nch = nmos2v, pch = pmos2v, mench = nmosmvt2v (low-Vt NMOS).\n')
        continue
    if re.match(r'//\s*(Design )?(library|cell|view) name:', line, re.I):
        continue
    line = re.sub(r'"/w/[^"]*"', '"<path removed>"', line)
    out.append(line)
open(dst, 'w').write(''.join(out))
print(f'removed {dropped} PDK include lines -> {dst}')
