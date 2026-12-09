# -*- coding: utf-8 -*-
"""第 VIII 卷《前端工程》的教学内容汇总。"""
from .vol8_a import CHAPTERS as _A
from .vol8_b import CHAPTERS as _B
from .vol8_c import CHAPTERS as _C
from .vol8_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("frontend", title): data for title, data in _RAW.items()}
