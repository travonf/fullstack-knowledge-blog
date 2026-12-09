# -*- coding: utf-8 -*-
"""第 VII 卷《容器与编排》的教学内容汇总。"""
from .vol7_a import CHAPTERS as _A
from .vol7_b import CHAPTERS as _B
from .vol7_c import CHAPTERS as _C
from .vol7_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("containers", title): data for title, data in _RAW.items()}
