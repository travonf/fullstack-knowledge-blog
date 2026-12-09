# -*- coding: utf-8 -*-
"""第 I 卷《计算机系统基础》的教学内容汇总。"""
from .vol1_a import CHAPTERS as _A
from .vol1_b import CHAPTERS as _B
from .vol1_c import CHAPTERS as _C
from .vol1_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("systems", title): data for title, data in _RAW.items()}
