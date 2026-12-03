"""Falha controlada para o experimento de fail-fast.

Se FALHAR_EM for igual à versão do Python do job (ex.: "3.13"), o teste falha. Com pytest -x,
o job termina logo, enquanto os outros jobs da matriz continuam rodando.
"""
import os
import sys

import pytest


def test_falha_injetada():
    alvo = os.environ.get("FALHAR_EM", "")
    versao = f"{sys.version_info.major}.{sys.version_info.minor}"
    if alvo and alvo == versao:
        pytest.fail(f"falha injetada para Python {versao}")
