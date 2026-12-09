# -*- coding: utf-8 -*-
"""第 XIX 卷《信息安全与密码学》的教学内容汇总。"""
from .vol19_a import CHAPTERS as _A
from .vol19_b import CHAPTERS as _B
from .vol19_c import CHAPTERS as _C
from .vol19_d import CHAPTERS as _D

_RAW = {}
for _part in (_A, _B, _C, _D):
    _RAW.update(_part)

CONTENT = {("security", title): data for title, data in _RAW.items()}
