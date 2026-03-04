import os
import zipfile
import requests
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from tqdm import tqdm
import pyreadstat

DATA_DIR = "data"
OECD_DIR = os.path.join(DATA_DIR, "oecd2018")
NCES_DIR = os.path.join(DATA_DIR, "nces2018")
os.makedirs(DATA_DIR, exist_ok=True)

OECD_URL  = "https://webfs.oecd.org/pisa2018/SPSS_STU_QQQ.zip"
NCES_RAWDATA_URL = "https://nces.ed.gov/pubs2021/data/2021019_rawdata.zip"

CONTINENT_MAP = {
    # Asia
    "SGP": "Asia", "MAC": "Asia", "TWN": "Asia", "TAP": "Asia",
    "JPN": "Asia", "KOR": "Asia", "HKG": "Asia", "VNM": "Asia",
    "MNG": "Asia", "KAZ": "Asia", "MYS": "Asia", "THA": "Asia",
    "IDN": "Asia", "PHL": "Asia", "UZB": "Asia", "KHM": "Asia",
    "BRN": "Asia",
    # Europe (incl. anglophone developed + post-Soviet)
    "EST": "Europe", "CAN": "Europe", "IRL": "Europe", "CHE": "Europe",
    "AUS": "Europe", "FIN": "Europe", "NZL": "Europe", "GBR": "Europe",
    "POL": "Europe", "CZE": "Europe", "DNK": "Europe", "SWE": "Europe",
    "BEL": "Europe", "AUT": "Europe", "SVN": "Europe", "LVA": "Europe",
    "DEU": "Europe", "NLD": "Europe", "FRA": "Europe", "PRT": "Europe",
    "ESP": "Europe", "HUN": "Europe", "LTU": "Europe", "ITA": "Europe",
    "NOR": "Europe", "HRV": "Europe", "TUR": "Europe", "MLT": "Europe",
    "SVK": "Europe", "ISL": "Europe", "SRB": "Europe", "UKR": "Europe",
    "GRC": "Europe", "ROU": "Europe", "BGR": "Europe", "MNE": "Europe",
    "MDA": "Europe", "CYP": "Europe", "XKX": "Europe", "KSV": "Europe",
    "ALB": "Europe", "MKD": "Europe", "BIH": "Europe", "AZE": "Europe",
    "GEO": "Europe", "LIE": "Europe", "LUX": "Europe",
    "ISR": "MENA",
    # PISA adjudicated sub-regions
    "QAZ": "Americas",  # Buenos Aires, Argentina
    "QCN": "Asia",      # China (B-S-J-Z)
    # Americas (Latin America & Caribbean)
    "BRA": "Americas", "ARG": "Americas", "COL": "Americas", "CHL": "Americas",
    "MEX": "Americas", "PAN": "Americas", "GTM": "Americas", "SLV": "Americas",
    "PRY": "Americas", "PER": "Americas", "URY": "Americas", "JAM": "Americas",
    "DOM": "Americas", "CRI": "Americas",
    # MENA
    "SAU": "MENA", "MAR": "MENA", "JOR": "MENA", "QAT": "MENA",
    "ARE": "MENA", "PSE": "MENA", "LBN": "MENA",
}

COUNTRY_NAMES = {
    "SGP": "Singapore", "MAC": "Macao", "TWN": "Taiwan", "TAP": "Taiwan",
    "JPN": "Japan", "KOR": "Korea", "HKG": "Hong Kong", "VNM": "Vietnam",
    "MNG": "Mongolia", "KAZ": "Kazakhstan", "MYS": "Malaysia", "THA": "Thailand",
    "IDN": "Indonesia", "PHL": "Philippines", "UZB": "Uzbekistan", "KHM": "Cambodia",
    "BRN": "Brunei Darussalam", "GEO": "Georgia",
    "EST": "Estonia", "CAN": "Canada", "IRL": "Ireland", "CHE": "Switzerland",
    "AUS": "Australia", "FIN": "Finland", "NZL": "New Zealand", "GBR": "United Kingdom",
    "POL": "Poland", "CZE": "Czechia", "DNK": "Denmark", "SWE": "Sweden",
    "BEL": "Belgium", "AUT": "Austria", "SVN": "Slovenia", "LVA": "Latvia",
    "DEU": "Germany", "NLD": "Netherlands", "FRA": "France", "PRT": "Portugal",
    "ESP": "Spain", "HUN": "Hungary", "LTU": "Lithuania", "ITA": "Italy",
    "NOR": "Norway", "HRV": "Croatia", "TUR": "Turkey", "MLT": "Malta",
    "SVK": "Slovakia", "ISL": "Iceland", "SRB": "Serbia", "UKR": "Ukraine",
    "GRC": "Greece", "ROU": "Romania", "BGR": "Bulgaria", "MNE": "Montenegro",
    "MDA": "Moldova", "CYP": "Cyprus", "XKX": "Kosovo", "KSV": "Kosovo",
    "ALB": "Albania", "MKD": "North Macedonia", "BIH": "Bosnia", "AZE": "Azerbaijan",
    "ISR": "Israel", "QAZ": "Buenos Aires", "QCN": "China (B-S-J-Z)",
    "BRA": "Brazil", "ARG": "Argentina", "COL": "Colombia", "CHL": "Chile",
    "MEX": "Mexico", "PAN": "Panama", "GTM": "Guatemala", "SLV": "El Salvador",
    "PRY": "Paraguay", "PER": "Peru", "URY": "Uruguay", "JAM": "Jamaica",
    "DOM": "Dominican Republic", "CRI": "Costa Rica",
    "SAU": "Saudi Arabia", "MAR": "Morocco", "JOR": "Jordan", "QAT": "Qatar",
    "ARE": "United Arab Emirates", "PSE": "Palestine", "LBN": "Lebanon",
    "USA": "United States",
}

# NCES PISA 2018 RACETHC codes (from pisa18_us_stud_pud.sps)
US_RACE_LABELS = {
    1: "U.S. Whites",
    2: "U.S. Blacks",
    3: "U.S. Hispanics",
    4: "U.S. Asians",
    5: "U.S. Two or More Races",
}

CONTINENT_COLORS = {
    "Americas": "#6b8cba",
    "Asia":     "#e8c84e",
    "Europe":   "#2ab8a4",
    "MENA":     "#d95040",
    "USA":      "#e870c8",
}

BG_COLOR = "#1a1a2e"


def download_file(url, filename):
    if os.path.exists(filename):
        print(f"{filename} already exists.")
        return
    print(f"Downloading {url}...")
    r = requests.get(url, stream=True)
    r.raise_for_status()
    total = int(r.headers.get("content-length", 0))
    with open(filename, "wb") as f, tqdm(total=total, unit="B", unit_scale=True) as pbar:
        for chunk in r.iter_content(chunk_size=65536):
            f.write(chunk)
            pbar.update(len(chunk))
    print("Download complete.")


def extract_zip(path, extract_to):
    if os.path.isdir(extract_to) and os.listdir(extract_to):
        print(f"{extract_to} already extracted.")
        return
    os.makedirs(extract_to, exist_ok=True)
    print(f"Extracting {path} -> {extract_to}...")
    with zipfile.ZipFile(path, "r") as z:
        z.extractall(extract_to)


def find_sav_file(search_dir):
    for root, _, files in os.walk(search_dir):
        for f in sorted(files):
            if f.lower().endswith(".sav"):
                return os.path.join(root, f)
    return None


def weighted_mean(df, value_cols, weight_col):
    w = df[weight_col]
    return np.mean([np.average(df[col], weights=w) for col in value_cols])


def load_nces_race(dat_path):
    """Parse the NCES fixed-width student file and return CNTSTUID -> RACETHC mapping.
    Layout from pisa18_us_stud_pud.sps (1-indexed, SPSS col positions):
      CNTSTUID cols 15-22, RACETHC cols 25-26
    """
    rows = []
    with open(dat_path, "r") as fh:
        for line in fh:
            try:
                cntstuid = int(line[14:22].strip())
                race_str = line[24:26].strip()
                race = int(race_str) if race_str else None
            except ValueError:
                continue
            rows.append({"CNTSTUID": cntstuid, "RACETHC": race})
    return pd.DataFrame(rows)


def compute_country_means(oecd_df):
    reading_cols = [f"PV{i}READ" for i in range(1, 11)]
    math_cols    = [f"PV{i}MATH" for i in range(1, 11)]
    science_cols = [f"PV{i}SCIE" for i in range(1, 11)]

    # Exclude USA — shown separately with racial breakdown
    df = oecd_df[oecd_df["CNT"] != "USA"]

    rows = []
    for code, group in tqdm(df.groupby("CNT"), desc="Countries"):
        r = weighted_mean(group, reading_cols, "W_FSTUWT")
        m = weighted_mean(group, math_cols,    "W_FSTUWT")
        s = weighted_mean(group, science_cols, "W_FSTUWT")
        rows.append({
            "Country":   COUNTRY_NAMES.get(code, code),
            "Reading":   r,
            "Math":      m,
            "Science":   s,
            "Overall":   np.mean([r, m, s]),
            "Continent": CONTINENT_MAP.get(code, "Americas"),
        })
    return pd.DataFrame(rows)


def compute_us_race_means(oecd_df, nces_race_df):
    reading_cols = [f"PV{i}READ" for i in range(1, 11)]
    math_cols    = [f"PV{i}MATH" for i in range(1, 11)]
    science_cols = [f"PV{i}SCIE" for i in range(1, 11)]

    usa = oecd_df[oecd_df["CNT"] == "USA"].copy()

    # Merge race variable in from NCES file on student ID
    usa = usa.merge(nces_race_df, on="CNTSTUID", how="left")

    rows = []

    # Overall US
    r = weighted_mean(usa, reading_cols, "W_FSTUWT")
    m = weighted_mean(usa, math_cols,    "W_FSTUWT")
    s = weighted_mean(usa, science_cols, "W_FSTUWT")
    rows.append({
        "Country": "United States", "Reading": r, "Math": m, "Science": s,
        "Overall": np.mean([r, m, s]), "Continent": "USA",
    })

    # By race
    matched = usa.dropna(subset=["RACETHC"])
    print(f"  USA rows with race info: {len(matched)} / {len(usa)}")
    for code, group in matched.groupby("RACETHC"):
        label = US_RACE_LABELS.get(int(code))
        if label is None:
            continue
        r = weighted_mean(group, reading_cols, "W_FSTUWT")
        m = weighted_mean(group, math_cols,    "W_FSTUWT")
        s = weighted_mean(group, science_cols, "W_FSTUWT")
        rows.append({
            "Country": label, "Reading": r, "Math": m, "Science": s,
            "Overall": np.mean([r, m, s]), "Continent": "USA",
        })

    return pd.DataFrame(rows)


def plot_results(df):
    df = df.sort_values("Overall", ascending=True).reset_index(drop=True)

    n = len(df)
    fig, ax = plt.subplots(figsize=(11, max(16, n * 0.21)))
    fig.patch.set_facecolor(BG_COLOR)
    ax.set_facecolor(BG_COLOR)

    colors = [CONTINENT_COLORS.get(c, "#888888") for c in df["Continent"]]
    ax.barh(df["Country"], df["Overall"], color=colors, height=0.75, edgecolor="none")

    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.spines["bottom"].set_visible(True)
    ax.spines["bottom"].set_color("#555555")
    ax.spines["bottom"].set_linewidth(0.5)

    ax.tick_params(axis="both", colors="white", labelsize=6.5)
    ax.tick_params(axis="x", color="#555555")
    ax.set_xlim(left=270)

    ax.set_xlabel(
        "Mean of PISA Reading, Mathematics, and Science Scores",
        color="#cccccc", fontsize=8, labelpad=8,
    )

    ax.set_title(
        "America Is a Global Leader in Educational Testing Results",
        color="white", fontsize=11, fontweight="bold", loc="center", pad=4,
    )
    ax.text(
        0.5, 1.013,
        "2018 PISA Performance With America Split by Race",
        transform=ax.transAxes, ha="center", color="#bbbbbb", fontsize=8.5,
        va="bottom",
    )

    legend_handles = [
        mpatches.Patch(facecolor=CONTINENT_COLORS[c], label=c)
        for c in ["Americas", "Asia", "Europe", "MENA", "USA"]
    ]
    legend = ax.legend(
        handles=legend_handles, loc="lower right",
        facecolor="#22223a", edgecolor="#44445a",
        labelcolor="white", title="Continent",
        title_fontsize=8, fontsize=7.5, framealpha=0.85,
    )
    legend.get_title().set_color("white")

    plt.tight_layout()
    plt.savefig("figure.png", dpi=150, bbox_inches="tight", facecolor=BG_COLOR)
    plt.close()
    print("Saved figure.png")


def main():
    oecd_zip = os.path.join(DATA_DIR, "oecd2018.zip")
    nces_zip = os.path.join(DATA_DIR, "nces2018_rawdata.zip")

    download_file(OECD_URL, oecd_zip)
    download_file(NCES_RAWDATA_URL, nces_zip)

    extract_zip(oecd_zip, OECD_DIR)
    extract_zip(nces_zip, NCES_DIR)

    print("Loading OECD 2018 file...")
    sav_path = find_sav_file(OECD_DIR)
    if sav_path is None:
        raise FileNotFoundError(f"No .sav file found in {OECD_DIR}")
    print(f"  Reading {sav_path}")
    oecd_df, _ = pyreadstat.read_sav(sav_path)

    dat_path = os.path.join(NCES_DIR, "pisa18_us_stud_pud.dat")
    print("Loading NCES 2018 race data...")
    nces_race_df = load_nces_race(dat_path)
    print(f"  {len(nces_race_df)} US student records with race info")

    country_df = compute_country_means(oecd_df)
    us_race_df = compute_us_race_means(oecd_df, nces_race_df)

    combined = pd.concat([country_df, us_race_df], ignore_index=True)
    combined.to_csv("results.csv", index=False)
    plot_results(combined)

    print("Done. Saved: results.csv and figure.png")


if __name__ == "__main__":
    main()
