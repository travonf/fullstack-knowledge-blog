# -*- coding: utf-8 -*-
"""第 V 卷《数据库系统》的教学内容汇总。"""
from .vol5_a import CHAPTERS as _A
from .vol5_b import CHAPTERS as _B
from .vol5_c import CHAPTERS as _C
from .vol5_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("database", title): data for title, data in _RAW.items()}
