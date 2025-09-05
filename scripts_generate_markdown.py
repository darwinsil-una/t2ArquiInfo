# scripts_generate_markdown.py
# Uso:
#   python scripts_generate_markdown.py --csv Laptops.csv --out content/laptops --force
#   (en Windows podrías usar: py scripts_generate_markdown.py ...)

import argparse, re, math, sys
from pathlib import Path
import pandas as pd

def log(msg): print(f"[mdgen] {msg}")

def slugify(*parts):
    s = "-".join([str(p) for p in parts if p]).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s or "item"

def to_float_safe(x):
    if x is None or (isinstance(x, float) and pd.isna(x)): return None
    s = str(x).strip().replace(",", ".")
    m = re.search(r"(\d+(\.\d+)?)", s)
    return float(m.group(1)) if m else None

def to_gb(val):
    if val is None or (isinstance(val, float) and pd.isna(val)): return None
    s = str(val).lower()
    m = re.search(r"(\d+(\.\d+)?)\s*(tb|gb|mb)", s)
    if not m:
        m2 = re.search(r"(\d+(\.\d+)?)", s)
        return int(float(m2.group(1))) if m2 else None
    num = float(m.group(1)); unit = m.group(3)
    if unit == "tb": return int(num*1024)
    if unit == "mb": return int(num/1024)
    return int(num)

def yaml_dump(d):
    lines = []
    for k, v in d.items():
        if v is None: continue
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            lines.append(f"{k}: {v}")
        else:
            s = str(v).replace('"', '\\"')
            lines.append(f'{k}: "{s}"')
    return "\n".join(lines)

def pick(df, *cands):
    for c in cands:
        if c in df.columns: return c
    return None

def main():
    ap = argparse.ArgumentParser(description="Generar Markdown desde un CSV de laptops.")
    ap.add_argument("--csv", required=True, help="Ruta al CSV (ej. Laptops.csv)")
    ap.add_argument("--out", default="content/laptops", help="Carpeta de salida para .md")
    ap.add_argument("--force", action="store_true", help="Sobrescribir si el archivo .md ya existe")
    args = ap.parse_args()

    csv_path = Path(args.csv)
    out_dir = Path(args.out)
    if not csv_path.exists():
        log(f"ERROR: No existe el CSV en {csv_path}")
        sys.exit(1)

    # Intentos de lectura robustos
    tried = [
        {"sep": ",", "encoding": "utf-8"},
        {"sep": ",", "encoding": "latin-1"},
        {"sep": ";", "encoding": "utf-8"},
        {"sep": ";", "encoding": "latin-1"},
    ]
    df = None
    for kw in tried:
        try:
            tmp = pd.read_csv(csv_path, **kw)
            if tmp.shape[1] > 1:
                df = tmp
                break
        except Exception:
            continue
    if df is None:
        log("ERROR: No se pudo leer el CSV (ver separador/encoding).")
        sys.exit(2)

    # Normaliza nombres de columnas
    df.rename(columns={c: re.sub(r"[^a-z0-9]+", "_", c.lower()).strip("_") for c in df.columns}, inplace=True)

    brand_col = pick(df, "brand","marca")
    model_col = pick(df, "model","model_name","modelo","product","nombre","name")
    os_col    = pick(df, "os","operating_system","sistema_operativo")
    cpu_col   = pick(df, "processor","procesador","cpu")
    gpu_col   = pick(df, "gpu","graphics","tarjeta_grafica","grafica")
    scr_in_c  = pick(df, "screen_size","screen_inches","pantalla_pulgadas","tamano_pantalla","tamaño_pantalla","display_inches")
    scr_cm_c  = pick(df, "screen_cm","pantalla_cm")
    ram_c     = pick(df, "ram_gb","ram","memoria","memoria_ram")
    sto_c     = pick(df, "storage_gb","storage_mb","storage","almacenamiento","disco","ssd","hdd")
    price_c   = pick(df, "price_usd","precio_usd","price","precio")

    if not brand_col:
        df["brand"] = "UnknownBrand"; brand_col = "brand"
    if not model_col:
        df["model"] = [f"Model{i+1}" for i in range(len(df))]; model_col = "model"

    # Pantalla
    screen_in = df[scr_in_c].apply(to_float_safe) if scr_in_c else pd.Series([None]*len(df))
    screen_cm = df[scr_cm_c].apply(to_float_safe) if scr_cm_c else pd.Series([None]*len(df))
    if scr_cm_c is None:
        screen_cm = screen_in.apply(lambda x: round(x*2.54,1) if isinstance(x,(int,float)) else None)
    if scr_in_c is None:
        screen_in = screen_cm.apply(lambda x: round(x/2.54,1) if isinstance(x,(int,float)) else None)

    # RAM / Storage a GB
    ram_gb = df[ram_c].apply(lambda v: to_gb(str(v)+" gb") if pd.notna(v) else None) if ram_c else pd.Series([None]*len(df))
    storage_gb = df[sto_c].apply(to_gb) if sto_c else pd.Series([None]*len(df))

    out_dir.mkdir(parents=True, exist_ok=True)
    written, skipped = 0, 0

    for i, row in df.iterrows():
        brand = str(row.get(brand_col, "") or "").strip()
        model = str(row.get(model_col, "") or "").strip()
        os_val = str(row.get(os_col, "") or "") if os_col else ""
        cpu    = str(row.get(cpu_col, "") or "") if cpu_col else ""
        gpu    = str(row.get(gpu_col, "") or "") if gpu_col else ""
        sc_in  = screen_in.iloc[i] if len(screen_in) else None
        sc_cm  = screen_cm.iloc[i] if len(screen_cm) else None
        ram    = ram_gb.iloc[i] if len(ram_gb) else None
        sto    = storage_gb.iloc[i] if len(storage_gb) else None
        price  = row.get(price_c, None) if price_c else None

        slug = slugify(brand, model)
        front = {
            "title": f"{brand} {model}".strip(),
            "brand": brand or None,
            "model": model or None,
            "os": os_val or None,
            "processor": cpu or None,
            "gpu": gpu or None,
            "screen_inches": sc_in,
            "screen_cm": sc_cm,
            "ram_gb": ram,
            "storage_gb": sto,
            "price_usd": float(price) if (str(price).replace('.','',1).isdigit()) else None,
            "slug": slug,
            "_path": f"/laptops/{slug}",
        }

        body = (
            f"# {front.get('title','Laptop')}\n\n"
            f"- **Marca:** {brand or 'N/D'}\n"
            f"- **Modelo:** {model or 'N/D'}\n"
            f"- **Sistema Operativo:** {os_val or 'N/D'}\n"
            f"- **Procesador:** {cpu or 'N/D'}\n"
            f"- **Pantalla:** {(str(sc_in)+' in / '+str(sc_cm)+' cm') if (sc_in or sc_cm) else 'N/D'}\n"
            f"- **RAM:** {(str(ram)+' GB') if ram is not None else 'N/D'}\n"
            f"- **Almacenamiento:** {(str(sto)+' GB') if sto is not None else 'N/D'}\n"
            f"- **GPU:** {gpu or 'N/D'}\n"
            f"- **Precio (USD):** {front.get('price_usd','N/D')}\n"
        )

        md_text = "---\n" + yaml_dump(front) + "\n---\n\n" + body
        out_path = out_dir / f"{slug}.md"

        if out_path.exists() and not args.force:
            skipped += 1
            continue

        out_path.write_text(md_text, encoding="utf-8")
        written += 1

    log(f"Listo. Escritos: {written} · Omitidos (ya existían): {skipped} · Carpeta: {out_dir}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
