# -*- coding: utf-8 -*-
"""第 IV 卷《虚拟化与云基础设施》的教学内容汇总。"""
from .vol4_a import CHAPTERS as _A
from .vol4_b import CHAPTERS as _B
from .vol4_c import CHAPTERS as _C
from .vol4_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("virtualization", title): data for title, data in _RAW.items()}
