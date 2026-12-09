# -*- coding: utf-8 -*-
"""第 XXIII 卷《可观测性与运维工程》的教学内容汇总。"""
from .vol23_a import CHAPTERS as _A
from .vol23_b import CHAPTERS as _B
from .vol23_c import CHAPTERS as _C
from .vol23_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("observability", title): data for title, data in _RAW.items()}
