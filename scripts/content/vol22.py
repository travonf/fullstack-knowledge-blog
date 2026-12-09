# -*- coding: utf-8 -*-
"""第 XXII 卷《UI/UX 与交互设计》的教学内容汇总。"""
from .vol22_a import CHAPTERS as _A
from .vol22_b import CHAPTERS as _B
from .vol22_c import CHAPTERS as _C
from .vol22_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("ux", title): data for title, data in _RAW.items()}
