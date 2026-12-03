import pytest

from app.service import count_primes


@pytest.mark.parametrize("limit,esperado", [(0, 0), (1, 0), (2, 1), (10, 4), (100, 25),
                                            (1_000_000, 78_498), (10_000_000, 664_579)])
def test_count_primes(limit, esperado):
    assert count_primes(limit) == esperado


def test_count_primes_grande():
    # Carga de CPU típica da API (alguns segundos em Python puro).
    assert count_primes(30_000_000) == 1_857_859
