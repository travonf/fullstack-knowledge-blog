# -*- coding: utf-8 -*-
"""第 XVII 卷《软件测试与质量工程》的教学内容汇总。"""
from .vol17_a import CHAPTERS as _A
from .vol17_b import CHAPTERS as _B
from .vol17_c import CHAPTERS as _C
from .vol17_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("testing", title): data for title, data in _RAW.items()}
