# -*- coding: utf-8 -*-
"""pytest 配置（队490 r3 修订轮 CPU 测试套·纯本地 CPU·0 机面）。候选域根入 sys.path（stubkit_r3 取用）。"""
import os
import shutil
import sys
import tempfile

import pytest

CAND = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir))
if CAND not in sys.path:
    sys.path.insert(0, CAND)
torch = pytest.importorskip("torch")   # 无 torch 环境＝整套 skip（如实标记）
_N = {"n": 0}


@pytest.fixture(scope="session")
def sk():
    import stubkit_r3 as _sk
    _sk.install_patch()
    os.environ["MVP152_WORKDIR"] = tempfile.mkdtemp(prefix="r490_test_")
    yield _sk
    shutil.rmtree(os.environ["MVP152_WORKDIR"], ignore_errors=True)


@pytest.fixture
def r3(sk):
    """每例新装 r3 候选模块（运行根由各例 tmp_path 承）。"""
    _N["n"] += 1
    return sk.load_mod(f"mvp152_r3_t{_N['n']}", os.path.join(CAND, "mvp152_r3.py"))
