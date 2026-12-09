# -*- coding: utf-8 -*-
"""第 VI 卷《分布式中间件》的教学内容汇总。"""
from .vol6_a import CHAPTERS as _A
from .vol6_b import CHAPTERS as _B
from .vol6_c import CHAPTERS as _C
from .vol6_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("middleware", title): data for title, data in _RAW.items()}
