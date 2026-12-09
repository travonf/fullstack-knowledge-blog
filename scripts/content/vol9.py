# -*- coding: utf-8 -*-
"""第 IX 卷《后端工程》的教学内容汇总。"""
from .vol9_a import CHAPTERS as _A
from .vol9_b import CHAPTERS as _B
from .vol9_c import CHAPTERS as _C
from .vol9_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("backend", title): data for title, data in _RAW.items()}
