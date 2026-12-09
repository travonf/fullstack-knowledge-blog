# -*- coding: utf-8 -*-
"""第 XV 卷《数据工程与数据平台》的教学内容汇总。"""
from .vol15_a import CHAPTERS as _A
from .vol15_b import CHAPTERS as _B
from .vol15_c import CHAPTERS as _C
from .vol15_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("data", title): data for title, data in _RAW.items()}
