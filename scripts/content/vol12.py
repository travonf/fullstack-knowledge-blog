# -*- coding: utf-8 -*-
"""第 XII 卷《混沌工程》的教学内容汇总。"""
from .vol12_a import CHAPTERS as _A
from .vol12_b import CHAPTERS as _B
from .vol12_c import CHAPTERS as _C
from .vol12_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("chaos", title): data for title, data in _RAW.items()}
