import pandas as pd
from pathlib import Path

# ===== Config =====
INPUT = r"C:\Users\Tarick\Documents\VS CODE\Prioriza\municipios.csv"
OUTPUT = r"C:\Users\Tarick\Documents\VS CODE\Prioriza\cidades.csv"

# Mapa IBGE -> UF (código da UF, não do município)
IBGE_TO_UF = {
    11: "RO", 12: "AC", 13: "AM", 14: "RR", 15: "PA", 16: "AP", 17: "TO",
    21: "MA", 22: "PI", 23: "CE", 24: "RN", 25: "PB", 26: "PE", 27: "AL", 28: "SE", 29: "BA",
    31: "MG", 32: "ES", 33: "RJ", 35: "SP",
    41: "PR", 42: "SC", 43: "RS",
    50: "MS", 51: "MT", 52: "GO", 53: "DF"
}

# ===== Load =====
df = pd.read_csv(INPUT, dtype=str)

# Renomeia colunas de nome/coords (não mexa em 'uf' aqui!)
rename_map = {}
if "nome" in df.columns:
    rename_map["nome"] = "cidade"
if "latitude" in df.columns:
    rename_map["latitude"] = "lat"
if "longitude" in df.columns:
    rename_map["longitude"] = "lon"
df = df.rename(columns=rename_map)

# Detecta e produz a coluna 'estado' (UF)
estado_series = None

if "uf" in df.columns:
    # Caso mais simples: já vem a sigla da UF
    estado_series = df["uf"].str.strip().str.upper()
elif "codigo_uf" in df.columns:
    # Converter para int antes de mapear
    estado_series = (
        df["codigo_uf"]
        .str.extract(r"(\d+)", expand=False)   # mantém só dígitos, se vier com texto
        .dropna()
        .astype(int)
        .map(IBGE_TO_UF)
    )
elif "codigo_estado" in df.columns:
    estado_series = (
        df["codigo_estado"]
        .str.extract(r"(\d+)", expand=False)
        .dropna()
        .astype(int)
        .map(IBGE_TO_UF)
    )
else:
    raise ValueError(
        "Não encontrei nenhuma coluna de UF. Esperava 'uf' (sigla) ou "
        "'codigo_uf' / 'codigo_estado' (código IBGE da UF)."
    )

df["estado"] = estado_series

# Garante colunas essenciais
need_cols = ["cidade", "estado", "lat", "lon"]
missing = [c for c in need_cols if c not in df.columns]
if missing:
    raise ValueError(f"Colunas faltando no CSV de origem: {missing}. Verifique o arquivo {INPUT!r}.")

# Converte lat/lon para número e limpa registros inválidos
df["lat"] = pd.to_numeric(df["lat"], errors="coerce")
df["lon"] = pd.to_numeric(df["lon"], errors="coerce")
df = df.dropna(subset=["cidade", "estado", "lat", "lon"])

# Mantém só o que interessa, remove duplicados
df = df[["cidade", "estado", "lat", "lon"]].drop_duplicates()

# Salva (utf-8-sig ajuda abrir no Excel)
Path(OUTPUT).parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT, index=False, encoding="utf-8-sig")

print(f"OK! Gerado {OUTPUT} com {len(df)} linhas.")