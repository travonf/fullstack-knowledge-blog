# -*- coding: utf-8 -*-
"""第 III 卷《存储系统》的教学内容汇总。"""
from .vol3_a import CHAPTERS as _A
from .vol3_b import CHAPTERS as _B
from .vol3_c import CHAPTERS as _C
from .vol3_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("storage", title): data for title, data in _RAW.items()}
