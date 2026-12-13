#!/usr/bin/env python3
"""Analisador didático de eventos de autenticação em formato key=value.

Formato esperado por linha:
2026-12-13T10:00:00Z service=ftp user=aluno1 src=192.0.2.10 result=fail

O script é defensivo: analisa registros existentes e não realiza autenticações.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from pathlib import Path
import re
import sys

FIELD_RE = re.compile(r"([a-zA-Z_]+)=([^\s]+)")


def parse_line(line: str):
    """Converte uma linha em evento; retorna None se estiver malformada."""
    parts = line.strip().split(maxsplit=1)
    if len(parts) != 2:
        return None
    timestamp, remainder = parts
    try:
        # Aceita ISO-8601 com Z ou deslocamento UTC.
        datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    except ValueError:
        return None

    fields = dict(FIELD_RE.findall(remainder))
    required = {"service", "user", "src", "result"}
    if not required.issubset(fields):
        return None
    return {
        "timestamp": timestamp,
        "service": fields["service"].lower(),
        "user": fields["user"],
        "src": fields["src"],
        "result": fields["result"].lower(),
    }


def analyze(path: Path, threshold: int):
    failures_by_source = Counter()
    failures_by_user = Counter()
    failures_by_service = Counter()
    malformed = 0
    total = 0

    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            event = parse_line(line)
            if event is None:
                malformed += 1
                continue
            total += 1
            if event["result"] in {"fail", "failed", "failure"}:
                failures_by_source[event["src"]] += 1
                failures_by_user[event["user"]] += 1
                failures_by_service[event["service"]] += 1

    print("=== Relatório de análise de autenticação ===")
    print(f"Arquivo: {path}")
    print(f"Eventos válidos: {total}")
    print(f"Linhas ignoradas/malformadas: {malformed}")
    print("\nFalhas por origem:")
    for key, count in failures_by_source.most_common():
        print(f"  {key}: {count}")
    print("\nFalhas por usuário:")
    for key, count in failures_by_user.most_common():
        print(f"  {key}: {count}")
    print("\nFalhas por serviço:")
    for key, count in failures_by_service.most_common():
        print(f"  {key}: {count}")

    print("\nSinais para investigação:")
    alerts = 0
    for source, count in failures_by_source.items():
        if count >= threshold:
            print(f"  [REVISAR] {count} falhas associadas à origem {source}")
            alerts += 1
    for user, count in failures_by_user.items():
        if count >= threshold:
            print(f"  [REVISAR] {count} falhas associadas à conta {user}")
            alerts += 1
    if alerts == 0:
        print("  Nenhum limiar heurístico foi atingido.")

    print("\nNota: alertas são indicadores, não confirmação de ataque.")


def main():
    parser = argparse.ArgumentParser(
        description="Analisa logs de autenticação já coletados."
    )
    parser.add_argument("arquivo", type=Path, help="Caminho do arquivo de log")
    parser.add_argument(
        "--threshold", type=int, default=5,
        help="Quantidade de falhas para sinalizar (padrão: 5)"
    )
    args = parser.parse_args()

    if args.threshold < 1:
        parser.error("--threshold deve ser maior que zero")
    if not args.arquivo.is_file():
        print(f"Erro: arquivo não encontrado: {args.arquivo}", file=sys.stderr)
        return 2

    analyze(args.arquivo, args.threshold)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
