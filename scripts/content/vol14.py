# -*- coding: utf-8 -*-
"""第 XIV 卷《软件工程与研发方法论》的教学内容汇总。"""
from .vol14_a import CHAPTERS as _A
from .vol14_b import CHAPTERS as _B
from .vol14_c import CHAPTERS as _C
from .vol14_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("engineering", title): data for title, data in _RAW.items()}
