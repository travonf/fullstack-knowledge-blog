# -*- coding: utf-8 -*-
"""第 XXI 卷《企业应用与业务系统》的教学内容汇总。"""
from .vol21_a import CHAPTERS as _A
from .vol21_b import CHAPTERS as _B
from .vol21_c import CHAPTERS as _C
from .vol21_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("enterprise", title): data for title, data in _RAW.items()}
