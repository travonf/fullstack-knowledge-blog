# -*- coding: utf-8 -*-
"""第 XI 卷《人工智能》的教学内容汇总。"""
from .vol11_a import CHAPTERS as _A
from .vol11_b import CHAPTERS as _B
from .vol11_c import CHAPTERS as _C
from .vol11_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("ai", title): data for title, data in _RAW.items()}
