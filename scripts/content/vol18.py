# -*- coding: utf-8 -*-
"""第 XVIII 卷《DevOps 与研发效能》的教学内容汇总。"""
from .vol18_a import CHAPTERS as _A
from .vol18_b import CHAPTERS as _B
from .vol18_c import CHAPTERS as _C
from .vol18_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("devops", title): data for title, data in _RAW.items()}
