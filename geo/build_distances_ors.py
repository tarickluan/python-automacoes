#!/usr/bin/env python3
# build_distances_ors.py
"""
Gera distances.json usando OpenRouteService Matrix API (1 origem -> N destinos).
Output: JSON { "cidade_normalizada|uf_normalizado": distancia_km, ... }

Entrada esperada: CSV (por ex. cidades.csv) com colunas:
  - cidade (ou city, municipio)
  - uf (ou estado)
  - lat (ou latitude)
  - lon (ou lng, longitude)

Uso:
  export ORS_API_KEY="sua_chave_aqui"
  python build_distances_ors.py --input cidades.csv --output distances.json --chunk 3000

Observações:
  - ORS aceita até ~3500 pares (origem x destino) por request em muitas configurações,
    então fazemos chunking. Ajuste --chunk se receber erro 6004.
  - Se não tiver coords (lat/lon), você precisa geocodificar antes (não incluído aqui).
"""

from __future__ import annotations
import os
import sys
import time
import json
import argparse
from typing import List, Tuple, Dict, Optional

import requests
import pandas as pd
import unicodedata

# optional nice progress bar
try:
    from tqdm import tqdm
except Exception:  # pragma: no cover
    tqdm = lambda x, **k: x  # fallback simple iterator


ORS_MATRIX_URL = "https://api.openrouteservice.org/v2/matrix/driving-car"
DEFAULT_CHUNK = 3000  # safe default (<= 3500 pairs per request for 1 origin)
RETRIES = 5
BACKOFF_BASE = 2.0  # seconds (exponential backoff)


def normalize_text(s: str) -> str:
    if not isinstance(s, str):
        return ""
    s = s.strip().lower()
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = " ".join(s.split())
    return s


def make_key(cidade: str, uf: str) -> str:
    return f"{normalize_text(cidade)}|{normalize_text(uf)}"


def find_column(df: pd.DataFrame, candidates: List[str]) -> Optional[str]:
    # retorna a coluna real do DataFrame que casa (case-insensitive) com alguma das candidatas
    lower_cols = {c.lower(): c for c in df.columns}
    for cand in candidates:
        if cand.lower() in lower_cols:
            return lower_cols[cand.lower()]
    # tenta match por contains
    for col in df.columns:
        cl = col.lower()
        for cand in candidates:
            if cand.lower() in cl or cl in cand.lower():
                return col
    return None


def chunk_list(lst: List, n: int):
    for i in range(0, len(lst), n):
        yield lst[i : i + n]


def call_matrix(api_key: str, locations: List[List[float]], chunk_id: int):
    headers = {
        "Authorization": api_key,
        "Content-Type": "application/json",
    }
    payload = {
        "locations": locations,           # list of [lon, lat] pairs
        "sources": [0],                  # index 0 = origem (Curitiba)
        "destinations": list(range(1, len(locations))),  # indices 1..N
        "metrics": ["distance"],
        "units": "km"                    # pedimos km
    }
    for attempt in range(1, RETRIES + 1):
        try:
            resp = requests.post(ORS_MATRIX_URL, json=payload, headers=headers, timeout=180)
        except requests.RequestException as exc:
            wait = BACKOFF_BASE ** attempt
            print(f"[chunk {chunk_id}] Network error: {exc}. retry in {wait:.0f}s (attempt {attempt}/{RETRIES})")
            time.sleep(wait)
            continue
        if resp.status_code == 200:
            return resp.json()
        # tratamento de rate limit / errors recuperáveis
        if resp.status_code in (429, 500, 502, 503, 504):
            wait = BACKOFF_BASE ** attempt
            print(f"[chunk {chunk_id}] HTTP {resp.status_code} - retry in {wait:.0f}s (attempt {attempt}/{RETRIES})")
            time.sleep(wait)
            continue
        # erro não recuperável
        try:
            msg = resp.json()
        except Exception:
            msg = resp.text
        raise RuntimeError(f"ORS returned HTTP {resp.status_code}: {msg}")
    raise RuntimeError(f"[chunk {chunk_id}] Failed after {RETRIES} attempts")


def build_distances_csv(
    input_csv: str,
    output_json: str,
    api_key: str,
    chunk_size: int = DEFAULT_CHUNK,
    origin_lon: float = -49.2733,
    origin_lat: float = -25.4284,
):
    df = pd.read_csv(input_csv, dtype=str)
    # mapear colunas
    col_cidade = find_column(df, ["cidade", "city", "municipio", "nome"])
    col_uf = find_column(df, ["uf", "estado", "state"])
    col_lat = find_column(df, ["lat", "latitude"])
    col_lon = find_column(df, ["lon", "lng", "longitude", "long"])

    if not (col_cidade and col_uf and col_lat and col_lon):
        print("Erro: não encontrei todas as colunas necessárias em", input_csv)
        print("Colunas detectadas:", list(df.columns))
        print("Precisa conter (alguma variação de): cidade, uf, lat, lon")
        sys.exit(1)

    # limpar e converter
    df = df[[col_cidade, col_uf, col_lat, col_lon]].drop_duplicates()
    df = df.rename(columns={col_cidade: "cidade", col_uf: "uf", col_lat: "lat", col_lon: "lon"})
    df["lat"] = pd.to_numeric(df["lat"], errors="coerce")
    df["lon"] = pd.to_numeric(df["lon"], errors="coerce")
    df = df.dropna(subset=["lat", "lon"])

    coords = [[float(row.lon), float(row.lat)] for _, row in df.iterrows()]  # ORS espera [lon, lat]
    keys = [make_key(row.cidade, row.uf) for _, row in df.iterrows()]

    total = len(coords)
    print(f"Total destinos válidos: {total}. Chunking por {chunk_size} destinos por request (1 origem -> N destinos).")

    dist_map: Dict[str, Optional[float]] = {}
    origin = [float(origin_lon), float(origin_lat)]

    chunk_id = 0
    for batch_idx, batch in enumerate(chunk_list(list(zip(coords, keys)), chunk_size)):
        chunk_id += 1
        batch_coords = [b[0] for b in batch]
        batch_keys = [b[1] for b in batch]
        locations = [origin] + batch_coords
        print(f"[chunk {chunk_id}] destinations: {len(batch_coords)} ... calling ORS")
        res_json = call_matrix(api_key, locations, chunk_id)
        distances = res_json.get("distances")
        if not distances:
            print(f"[chunk {chunk_id}] Nenhuma distância retornada (verifique logs ORS). Salvando None para este batch.")
            for k in batch_keys:
                dist_map[k] = None
            continue
        # distances é uma matriz; como sources=[0] distances[0] contém distâncias origem->destinations
        row0 = distances[0]
        if len(row0) != len(batch_coords):
            print(f"[chunk {chunk_id}] aviso: número de distâncias retornadas ({len(row0)}) != destinos ({len(batch_coords)})")
        for j, val in enumerate(row0):
            key = batch_keys[j]
            dist_map[key] = None if val is None else float(val)  # já em km (units: km)

    # salvar JSON
    with open(output_json, "w", encoding="utf-8") as fh:
        json.dump(dist_map, fh, ensure_ascii=False, indent=2)
    print(f"Distances saved to {output_json} ({len(dist_map)} keys).")
    missing = sum(1 for v in dist_map.values() if v is None)
    print(f"Missing/None distances: {missing} (rever casos se necessário).")


def main():
    parser = argparse.ArgumentParser(description="Build distances.json (ORS matrix 1->N)")
    parser.add_argument("--input", "-i", default="cidades.csv", help="CSV input with cidade, uf, lat, lon")
    parser.add_argument("--output", "-o", default="distances.json", help="Output JSON file")
    parser.add_argument("--api-key", "-k", default=None, help="OpenRouteService API key (ou use env ORS_API_KEY)")
    parser.add_argument("--chunk", type=int, default=DEFAULT_CHUNK, help="Destinations per request (<= 3500 recommended)")
    parser.add_argument("--origin-lon", type=float, default=-49.2733, help="Curitiba longitude (default)")
    parser.add_argument("--origin-lat", type=float, default=-25.4284, help="Curitiba latitude (default)")
    args = parser.parse_args()

    api_key = args.api_key or os.environ.get("ORS_API_KEY")
    if not api_key:
        print("ERRO: precisa fornecer a API key via --api-key ou variavel de ambiente ORS_API_KEY")
        sys.exit(1)

    build_distances_csv(args.input, args.output, api_key, chunk_size=args.chunk,
                        origin_lon=args.origin_lon, origin_lat=args.origin_lat)


if __name__ == "__main__":
    main()