# -*- coding: utf-8 -*-
"""第 II 卷《计算机网络》的教学内容汇总。"""
from .vol2_a import CHAPTERS as _A
from .vol2_b import CHAPTERS as _B
from .vol2_c import CHAPTERS as _C
from .vol2_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("network", title): data for title, data in _RAW.items()}
