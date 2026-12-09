# -*- coding: utf-8 -*-
"""第 XVI 卷《编程语言与编译技术》的教学内容汇总。"""
from .vol16_a import CHAPTERS as _A
from .vol16_b import CHAPTERS as _B
from .vol16_c import CHAPTERS as _C
from .vol16_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("language", title): data for title, data in _RAW.items()}
