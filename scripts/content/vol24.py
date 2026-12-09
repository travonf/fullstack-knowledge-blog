# -*- coding: utf-8 -*-
"""第 XXIV 卷《AI Agent 与智能应用工程》的教学内容汇总。"""
from .vol24_a import CHAPTERS as _A
from .vol24_b import CHAPTERS as _B
from .vol24_c import CHAPTERS as _C
from .vol24_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("agents", title): data for title, data in _RAW.items()}
