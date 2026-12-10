"""Copy a TemplateFlow UNCInfant T1w with the voxel values of its UNC file.

The nine T1w images of tpl-UNCInfant (T1w, desc-brain_T1w and desc-cerebrum_T1w of each
cohort) held trunc(1e4 x / P99.9(x)) of UNC's values x, an intake step of 2020 with a
different factor for each file. UNC distributes them as int16 integers without scaling in
the UNC 0-1-2 infant atlases (UNCInfant012Atlas_20140325.tar.gz, release V2.3; the files of
release V2.6 hold the same data): infant-{neo,1yr,2yr}-withSkull.nii (T1w),
infant-*-withCerebellum.nii (desc-brain_T1w) and infant-*.nii (desc-cerebrum_T1w), for
cohorts 1, 2 and 3.

This script keeps the TemplateFlow file's header and writes UNC's voxel values, with
scl_slope 1 and scl_inter 0 and the sform and qform codes 5 (template). It stops unless
both files are int16 on the same grid (dimensions, voxel sizes and sform rows) and the UNC
file is stored without scaling. UNC_FILE may be gzipped or not.

Usage: python restore_t1w.py UNC_FILE TEMPLATEFLOW_FILE OUT_FILE
"""

import gzip
import struct
import sys

import numpy as np

unc, current, out = sys.argv[1:4]


def read(path):
    with open(path, 'rb') as f:
        raw = f.read()
    if raw[:2] == b'\x1f\x8b':
        raw = gzip.decompress(raw)
    order = next((o for o in '<>' if struct.unpack(f'{o}i', raw[:4])[0] == 348), None)
    if order is None or raw[344:348] != b'n+1\0':
        raise SystemExit(f'{path}: not a single-file NIfTI-1 image')
    return order, raw


def fields(order, raw):
    return {
        'dim': struct.unpack(f'{order}8h', raw[40:56]),
        'datatype': struct.unpack(f'{order}h', raw[70:72])[0],
        'zooms': struct.unpack(f'{order}3f', raw[80:92]),
        'srow': struct.unpack(f'{order}12f', raw[280:328]),
        'offset': int(struct.unpack(f'{order}f', raw[108:112])[0]),
        'scaling': struct.unpack(f'{order}ff', raw[112:120]),
    }


order, raw = read(current)
up_order, up_raw = read(unc)
tf, up = fields(order, raw), fields(up_order, up_raw)
for key in ('dim', 'zooms', 'srow'):
    if tf[key] != up[key]:
        raise SystemExit(f'{key} differs: {tf[key]} (TemplateFlow) and {up[key]} (UNC)')
if tf['datatype'] != 4 or up['datatype'] != 4:
    raise SystemExit('expected int16 in both files')
if any(v not in (0.0, 1.0) for v in up['scaling']) or up['scaling'][1] != 0.0:
    raise SystemExit(f'UNC file stored with scaling {up["scaling"]}')

count = int(np.prod(tf['dim'][1:tf['dim'][0] + 1]))
data = np.frombuffer(up_raw, dtype=up_order + 'i2', count=count, offset=up['offset'])
if len(raw) != tf['offset'] + 2 * count:
    raise SystemExit(f'{current}: unexpected size')

header = bytearray(raw[:tf['offset']])
header[112:120] = struct.pack(f'{order}ff', 1.0, 0.0)
header[252:256] = struct.pack(f'{order}hh', 5, 5)
with open(out, 'wb') as f, gzip.GzipFile(filename='', mode='wb', fileobj=f, mtime=0) as g:
    g.write(bytes(header) + data.astype(order + 'i2').tobytes())
