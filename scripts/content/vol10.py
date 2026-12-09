# -*- coding: utf-8 -*-
"""第 X 卷《可靠性、安全与平台治理》的教学内容汇总。"""
from .vol10_a import CHAPTERS as _A
from .vol10_b import CHAPTERS as _B
from .vol10_c import CHAPTERS as _C
from .vol10_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("reliability", title): data for title, data in _RAW.items()}
