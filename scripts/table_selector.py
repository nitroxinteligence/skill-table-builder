#!/usr/bin/env python3
"""
Builder Table - Seletor e Recomendador de Mesas Mastermind (100 Lideres, de 5 em 5).
Subcomandos:
  - list      : lista os 100 lideres (opcionalmente filtrando por pilar)
  - search    : busca lideres por nome, tema ou modelo mental
  - pick      : monta a mesa exata com 5 (ou N) IDs escolhidos
  - recommend : recomenda automaticamente uma mesa equilibrada de 5 lideres para o dilema informado
"""

import argparse
import json
import re
from pathlib import Path

CATALOG_PATH = Path(__file__).resolve().parent.parent / "resources" / "leaders_catalog.json"

PRESET_TABLES = {
    "classica": [1, 11, 31, 10, 21],
    "crise": [16, 99, 12, 21, 56],
    "negocios": [41, 34, 51, 43, 63],
    "inovacao": [31, 32, 71, 35, 76],
    "pessoas": [10, 33, 82, 66, 65],
    "negociacao": [95, 15, 27, 83, 87],
    "proposito": [1, 2, 3, 29, 22],
    "performance": [61, 91, 26, 93, 69],
}

ROLE_SLOTS = [
    ("etica", ["espiritual", "etica", "filosofia"]),
    ("estrategia", ["estrategia", "negociacao"]),
    ("execucao", ["inovacao", "gestao", "brasil"]),
    ("racionalidade", ["capital", "ciencia"]),
    ("humano_performance", ["comunicacao", "resiliencia"]),
]


def load_catalog() -> list[dict]:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def score_leader(leader: dict, tokens: set[str]) -> int:
    blob = " ".join([
        leader["name"],
        leader["pillar"],
        leader["mental_model"],
        leader["style"],
        " ".join(leader.get("tags", [])),
    ]).lower()
    return sum(2 for t in tokens if t in blob)


def cmd_list(args):
    cat = load_catalog()
    if args.pillar:
        cat = [x for x in cat if args.pillar.lower() in x["pillar"].lower()]
    out = [{"id": x["id"], "name": x["name"], "pillar": x["pillar"], "mental_model": x["mental_model"]} for x in cat]
    print(json.dumps({"total": len(out), "leaders": out}, ensure_ascii=False, indent=2))


def cmd_search(args):
    cat = load_catalog()
    q = args.query.lower()
    hits = [
        x for x in cat
        if q in x["name"].lower()
        or q in x["pillar"].lower()
        or q in x["mental_model"].lower()
        or any(q in t.lower() for t in x.get("tags", []))
    ]
    print(json.dumps({"query": args.query, "total": len(hits), "leaders": hits}, ensure_ascii=False, indent=2))


def cmd_pick(args):
    cat = {x["id"]: x for x in load_catalog()}
    if args.preset:
        ids = PRESET_TABLES.get(args.preset.lower(), [])
        if not ids:
            print(json.dumps({"ok": False, "error": f"Preset desconhecido. Opcoes: {list(PRESET_TABLES.keys())}"}, ensure_ascii=False))
            return
    else:
        ids = [int(i.strip()) for i in args.ids.split(",") if i.strip().isdigit()]
    picked = [cat[i] for i in ids if i in cat]
    print(json.dumps({"ok": True, "seat_count": len(picked), "table": picked}, ensure_ascii=False, indent=2))


def cmd_recommend(args):
    cat = load_catalog()
    tokens = set(re.findall(r"[a-zA-Z0-9]{3,}", args.dilemma.lower()))
    selected = []
    used_ids = set()

    for slot_name, pillar_hints in ROLE_SLOTS:
        candidates = [
            x for x in cat
            if x["id"] not in used_ids and any(h in x["pillar"].lower() for h in pillar_hints)
        ]
        candidates.sort(key=lambda x: (-score_leader(x, tokens), x["id"]))
        if candidates:
            top = candidates[0]
            used_ids.add(top["id"])
            selected.append({"seat_role": slot_name, **top})

    print(json.dumps({
        "ok": True,
        "dilemma": args.dilemma,
        "seat_count": len(selected),
        "recommended_table": selected,
    }, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Builder Table - Seletor de Mesa dos 100 Lideres")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list")
    p_list.add_argument("--pillar", default="")
    p_list.set_defaults(func=cmd_list)

    p_search = sub.add_parser("search")
    p_search.add_argument("--query", required=True)
    p_search.set_defaults(func=cmd_search)

    p_pick = sub.add_parser("pick")
    p_pick.add_argument("--ids", default="", help="Ex: 1,11,31,10,41")
    p_pick.add_argument("--preset", default="", help="Ex: classica, crise, negocios, inovacao, pessoas, negociacao, proposito, performance")
    p_pick.set_defaults(func=cmd_pick)

    p_rec = sub.add_parser("recommend")
    p_rec.add_argument("--dilemma", required=True)
    p_rec.set_defaults(func=cmd_recommend)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
