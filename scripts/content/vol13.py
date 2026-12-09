# -*- coding: utf-8 -*-
"""第 XIII 卷《软件架构与系统设计》的教学内容汇总。"""
from .vol13_a import CHAPTERS as _A
from .vol13_b import CHAPTERS as _B
from .vol13_c import CHAPTERS as _C
from .vol13_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("architecture", title): data for title, data in _RAW.items()}
