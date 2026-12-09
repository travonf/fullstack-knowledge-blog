# -*- coding: utf-8 -*-
"""第 XX 卷《API 设计与集成架构》的教学内容汇总。"""
from .vol20_a import CHAPTERS as _A
from .vol20_b import CHAPTERS as _B
from .vol20_c import CHAPTERS as _C
from .vol20_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("api", title): data for title, data in _RAW.items()}
