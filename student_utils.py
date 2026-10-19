# -*- coding: utf-8 -*-
"""student_utils.py - 实验4配套模块"""


def parse_student(line):
    """将一行 'name,score' 解析为字典。

    - 字段数量必须为 2
    - 姓名不能为空
    - 成绩必须为 0~100 的整数
    不满足时抛出 ValueError。
    """
    parts = line.strip().split(",")
    if len(parts) != 2:
        raise ValueError(f"字段数量不为2: {line!r}")
    name, score_str = parts
    if name == "":
        raise ValueError(f"姓名为空: {line!r}")
    try:
        score = int(score_str)
    except ValueError:
        raise ValueError(f"成绩不是整数: {line!r}")
    if not (0 <= score <= 100):
        raise ValueError(f"成绩超出0~100: {line!r}")
    return {"name": name, "score": score}
