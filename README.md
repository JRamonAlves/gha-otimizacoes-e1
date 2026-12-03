# API de contagem de primos: pipeline de CI/CD com Helm

Projeto usado no experimento E1 de um trabalho de reprodução de Bouzenia e Pradel, "Resource
Usage and Optimization Opportunities in Workflows of GitHub Actions" (ICSE 2024).

A aplicação é a API CPU-bound da atividade 2: um serviço FastAPI que conta os primos até um
limite com o crivo de Eratóstenes (`GET /primes/count?limit=1000000`).

## Pipeline

`.github/workflows/pipeline.yml` (reutilizável):

1. **test**: matriz Python 3.12, 3.13 e 3.14; `pip install` e `pytest`.
2. **deploy**: build da imagem Docker, cluster kind no próprio runner, `helm upgrade --install`
   do chart `chart/api-cpu-bound`, espera o pod ficar pronto e faz um teste de fumaça.

Os workflows `e1-*.yml` chamam o pipeline com uma otimização ligada ou desligada:

| Workflow | Variante |
|---|---|
| `e1-base.yml` | sem otimizações |
| `e1-cache.yml` | cache de pip (`setup-python`) e de camadas Docker (`type=gha`) |
| `e1-failfast-on.yml` / `-off.yml` | `fail-fast` ligado/desligado, com falha injetada no Python 3.12 |
| `e1-cancel-sem.yml` / `-com.yml` | sem/com `concurrency` + `cancel-in-progress` |
| `e1-timeout-padrao.yml` / `-10.yml` | implantação que trava, com timeout padrão (360 min) ou 10 min |
| `e1-push-base.yml` / `-filtro.yml` | push na branch `exp-push`, sem/com `paths-ignore` |

## Executar localmente

```bash
pip install -r requirements-dev.txt
pytest -q
docker build -t api-cpu-bound .
docker run --rm -p 8000:8000 api-cpu-bound
```
