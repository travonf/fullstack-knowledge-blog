# -*- coding: utf-8 -*-
"""分卷教学内容包。

每个卷一个 `volN.py` 模块，模块内是 `CONTENT[(book_key, chapter_title)] = {...}`。
这里按卷号顺序尝试导入，缺失的卷自动跳过，未收录的章节仍走通用模板。
"""
import importlib

CONTENT = {}
for _i in range(1, 25):
    try:
        _mod = importlib.import_module(f".vol{_i}", __name__)
    except ModuleNotFoundError:
        continue
    CONTENT.update(_mod.CONTENT)
