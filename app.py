import html
import math
import time

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from knapsack import knapsack_iteratif, knapsack_rekursif

st.set_page_config(page_title="Knapsack Wisata", page_icon="🧭", layout="wide")

GITHUB_URL = "https://github.com/noval110/knapsack-wisata-aka"
WARNA_REK = "#F97316"
WARNA_IT = "#DB2777"

# gaya
st.markdown(
    """
<style>
:root {
    --judul: #0F172A; --teks: #475569; --redup: #64748B; --garis: #E2E8F0;
    --pink: #DB2777; --pink-tua: #BE185D; --oranye: #F97316;
}
[data-testid="stHeader"], [data-testid="stHeaderActionElements"] {display: none;}
[data-testid="stMainBlockContainer"] {max-width: 1160px; padding-top: 1.25rem; padding-bottom: 2rem;}
.stMarkdown [data-testid="stMarkdownContainer"] {margin-bottom: 0;}

/* navbar */
.navbar {display: flex; justify-content: space-between; align-items: center;}
.merek {display: flex; align-items: center; gap: 0.65rem; font-weight: 600; color: var(--judul);}
.logo {
    width: 32px; height: 32px; border-radius: 9px; background: var(--pink); color: #FFFFFF;
    display: grid; place-items: center; font-size: 0.95rem;
}
.stMarkdown a.tombol-github {
    border: 1px solid var(--garis); border-radius: 10px; padding: 0.4rem 0.9rem; background: #FFFFFF;
    font-size: 0.85rem; font-weight: 600; color: var(--judul); text-decoration: none;
}
.stMarkdown a.tombol-github:hover {border-color: var(--pink); color: var(--pink);}

/* hero */
.hero {padding: 2.5rem 0 1.5rem;}
.hero-label {font-size: 0.9rem; color: var(--redup);}
.stMarkdown .hero h1 {
    font-size: 2.6rem; font-weight: 700; line-height: 1.2; letter-spacing: -0.01em;
    color: var(--judul); margin: 0; padding: 0.5rem 0 0.75rem;
}
.hero-teks {color: var(--teks); line-height: 1.65; max-width: 640px;}

/* judul bagian */
.stMarkdown .bagian h2 {font-size: 1.45rem; font-weight: 700; letter-spacing: -0.02em; color: var(--judul); margin: 0; padding: 1rem 0 0.3rem;}
.bagian div {color: var(--teks); max-width: 720px; line-height: 1.6;}

/* tab */
.stTabs [role="tablist"] {
    width: fit-content; max-width: 100%; gap: 0.25rem; padding: 0.3rem;
    background: #FFFFFF; border: 1px solid var(--garis); border-radius: 14px;
}
.stTabs [role="tab"] {height: auto; padding: 0.55rem 1.1rem; border-radius: 10px; color: var(--teks);}
.stTabs [role="tab"] p {font-size: 0.9rem; font-weight: 600;}
.stTabs [role="tab"]:hover {color: var(--pink);}
.stTabs [role="tab"][aria-selected="true"] {background: var(--pink); color: #FFFFFF;}
.stTabs .react-aria-SelectionIndicator, .stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] {display: none;}
.stTabs [role="tablist"]::after, .stTabs [role="tablist"]::before {display: none;}

/* panel dan tombol */
[class*="st-key-panel"] {background: #FFFFFF; border-color: var(--garis); border-radius: 18px; padding: 1.5rem;}
[data-testid="stExpander"] details {background: #FFFFFF; border-color: var(--garis); border-radius: 14px;}
.stButton button[kind="primary"] {border-radius: 12px; padding: 0.6rem 1.4rem;}
.stButton button[kind="primary"] p {font-weight: 600;}
.stButton button[kind="primary"]:hover {background: var(--pink-tua); border-color: var(--pink-tua);}

/* kartu angka */
.grid-angka {display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem;}
.grid-angka.tiga {grid-template-columns: repeat(3, 1fr);}
.angka {background: #FFFFFF; border: 1px solid var(--garis); border-radius: 16px; padding: 1.1rem 1.25rem;}
.angka .label {font-size: 0.8rem; color: var(--redup); margin-bottom: 0.3rem;}
.angka .nilai {font-size: 1.5rem; font-weight: 700; letter-spacing: -0.02em; line-height: 1.25; color: var(--judul);}
.angka .nilai.pink {color: var(--pink);}
.angka .nilai.oranye {color: var(--oranye);}

/* kartu destinasi */
.grid-destinasi {display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem;}
.destinasi {
    display: flex; flex-direction: column; background: #FFFFFF; border: 1px solid var(--garis);
    border-radius: 18px; padding: 1.25rem; transition: border-color 0.15s ease, transform 0.15s ease;
}
.destinasi:hover {border-color: var(--pink); transform: translateY(-3px);}
.destinasi .atas, .destinasi .bawah {display: flex; justify-content: space-between; align-items: center;}
.kategori {font-size: 0.82rem; font-weight: 500; color: var(--pink);}
.nomor {font-size: 0.8rem; color: var(--redup);}
.destinasi .nama {font-size: 1.05rem; font-weight: 700; letter-spacing: -0.01em; line-height: 1.35; color: var(--judul); margin: 0.9rem 0 0.4rem;}
.destinasi .deskripsi {
    font-size: 0.87rem; line-height: 1.6; color: var(--teks); margin-bottom: 1rem;
    display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;
}
.destinasi .bawah {margin-top: auto; padding-top: 0.85rem; border-top: 1px solid var(--garis); color: var(--judul); font-weight: 600; font-size: 0.9rem;}

.catatan {font-size: 0.82rem; color: var(--redup);}
.kaki {
    display: flex; justify-content: space-between; flex-wrap: wrap; gap: 0.5rem; margin-top: 2rem;
    padding-top: 1.25rem; border-top: 1px solid var(--garis); font-size: 0.82rem; color: var(--redup);
}
.stMarkdown .kaki a {color: var(--pink); text-decoration: none;}

/* tablet dan hp */
@media (max-width: 1000px) {
    .grid-angka, .grid-destinasi {grid-template-columns: repeat(2, 1fr);}
}
@media (max-width: 800px) {
    .hero {padding: 1.5rem 0 1rem;}
    .stMarkdown .hero h1 {font-size: 2rem;}
}
@media (max-width: 600px) {
    .grid-destinasi, .grid-angka.tiga {grid-template-columns: 1fr;}
    .grid-angka {gap: 0.75rem;}
    .angka {padding: 0.9rem 1rem;}
    .angka .nilai {font-size: 1.3rem;}
    .stTabs [role="tab"] {padding: 0.5rem;}
    .stTabs [role="tab"] p {font-size: 0.75rem;}
}
</style>
""",
    unsafe_allow_html=True,
)


# data
@st.cache_data
def load_data():
    df = pd.read_csv("Dataset/tourism_with_id.csv")
    data = df[df["Price"] > 0].copy()                                   # buang destinasi gratis
    data["Price_k"] = data["Price"].apply(lambda x: math.ceil(x / 1000))  # harga dalam ribu rupiah
    if "Description" not in data.columns:
        data["Description"] = ""
    kolom = ["Place_Name", "City", "Category", "Description", "Price", "Price_k", "Rating"]
    return data[kolom].reset_index(drop=True)


def rupiah(x):
    return "Rp" + f"{int(x):,}".replace(",", ".")


# komponen tampilan
def tampilkan(isi):
    st.markdown(isi, unsafe_allow_html=True)


def judul_bagian(judul, subjudul):
    tampilkan(f'<div class="bagian"><h2>{judul}</h2><div>{subjudul}</div></div>')


def kartu_angka(items):
    kelas = "grid-angka tiga" if len(items) == 3 else "grid-angka"
    isi = "".join(
        f'<div class="angka"><div class="label">{label}</div><div class="nilai {warna}">{nilai}</div></div>'
        for label, nilai, warna in items
    )
    tampilkan(f'<div class="{kelas}">{isi}</div>')


def kartu_destinasi(df):
    isi = ""
    for i, r in enumerate(df.itertuples(), start=1):
        deskripsi = " ".join(str(r.Description).replace("\\n", " ").split())
        isi += (
            f'<div class="destinasi">'
            f'<div class="atas"><span class="kategori">{html.escape(r.Category)}</span><span class="nomor">#{i:02d}</span></div>'
            f'<div class="nama">{html.escape(r.Place_Name)}</div>'
            f'<div class="deskripsi">{html.escape(deskripsi)}</div>'
            f'<div class="bawah"><span class="harga">{rupiah(r.Price)}</span><span>★ {r.Rating}</span></div>'
            f'</div>'
        )
    tampilkan(f'<div class="grid-destinasi">{isi}</div>')


data = load_data()

# navbar
tampilkan(
    f'<div class="navbar"><div class="merek"><span class="logo">K</span>Knapsack Wisata</div>'
    f'<a class="tombol-github" href="{GITHUB_URL}" target="_blank">GitHub ↗</a></div>'
)

# hero
tampilkan(
    f"""
<div class="hero">
  <div class="hero-label">Tugas Besar Analisis Kompleksitas Algoritma</div>
  <h1>Liburan maksimal, anggaran tetap aman.</h1>
  <div class="hero-teks">Cari kombinasi dari {len(data)} destinasi wisata berbayar di {data['City'].nunique()} kota dengan total rating tertinggi tanpa melebihi anggaran, lalu bandingkan kecepatan 0/1 Knapsack versi rekursif dan iteratif.</div>
</div>
"""
)

tab1, tab2 = st.tabs(["Rekomendasi Destinasi", "Perbandingan Running Time"])

# rekomendasi
with tab1:
    judul_bagian("Susun rencana liburan", "Pilih kota, kategori, dan anggaran untuk mendapatkan kombinasi destinasi terbaik.")

    with st.container(border=True, key="panel_rekomendasi"):
        c1, c2, c3 = st.columns([1, 1.4, 1])
        with c1:
            kota = st.selectbox("Kota tujuan", sorted(data["City"].unique()))
        sub_kota = data[data["City"] == kota]
        with c2:
            kategori = st.multiselect(
                "Kategori", sorted(sub_kota["Category"].unique()), placeholder="Semua kategori"
            )
        with c3:
            budget = st.number_input(
                "Anggaran (Rp)", min_value=1000, max_value=2_000_000, value=100_000, step=5000
            )
        cari = st.button("Cari kombinasi terbaik", type="primary")

    if cari:
        sub = sub_kota if not kategori else sub_kota[sub_kota["Category"].isin(kategori)]
        sub = sub.reset_index(drop=True)
        W = int(budget // 1000)

        mulai = time.perf_counter()
        total_rating, idx = knapsack_iteratif(sub["Price_k"].tolist(), sub["Rating"].tolist(), W)
        durasi = (time.perf_counter() - mulai) * 1000

        if not idx:
            st.warning("Tidak ada destinasi yang muat dalam anggaran ini.")
        else:
            pilih = sub.iloc[idx]
            kartu_angka([
                ("Destinasi terpilih", len(pilih), ""),
                ("Total biaya", rupiah(pilih["Price"].sum()), ""),
                ("Sisa anggaran", rupiah(budget - pilih["Price"].sum()), ""),
                ("Total rating", round(total_rating, 1), "pink"),
            ])
            kartu_destinasi(pilih.sort_values("Rating", ascending=False))

        tampilkan(
            f'<div class="catatan">Dihitung dengan versi iteratif dari {len(sub)} destinasi berbayar di {kota} '
            f'dalam {durasi:.2f} ms. Versi rekursif tidak dipakai di sini karena terlalu lambat untuk '
            f'data sebanyak ini. Destinasi gratis tidak dihitung karena tidak memakai anggaran.</div>'
        )

# running time
with tab2:
    judul_bagian(
        "Adu cepat rekursif dan iteratif",
        "Untuk setiap n, destinasi diambil secara acak lalu dihitung dengan kedua versi pada sampel yang sama. "
        "Pengujian diulang beberapa kali dan running time-nya dirata-rata.",
    )

    with st.container(border=True, key="panel_pengujian"):
        c1, c2, c3 = st.columns(3, gap="medium")
        n_max = c1.slider("n maksimum", 5, 24, 20)
        W_uji = c2.slider("Anggaran (ribu rupiah)", 50, 200, 100, step=10)
        repetisi = c3.slider("Percobaan per n", 1, 10, 5)
        uji = st.button("Jalankan pengujian", type="primary")

    if uji:
        n_list = list(range(5, n_max + 1))
        hasil = []
        progress = st.progress(0.0, text="Menguji...")

        for k, n in enumerate(n_list):
            waktu_rek, waktu_it = [], []
            for r in range(repetisi):
                sampel = data.sample(n, random_state=r)
                harga = sampel["Price_k"].tolist()
                rating = sampel["Rating"].tolist()

                mulai = time.perf_counter()
                knapsack_iteratif(harga, rating, W_uji)
                waktu_it.append(time.perf_counter() - mulai)

                mulai = time.perf_counter()
                knapsack_rekursif(harga, rating, W_uji, n)
                waktu_rek.append(time.perf_counter() - mulai)

            hasil.append({
                "n": n,
                "Rekursif (ms)": sum(waktu_rek) / repetisi * 1000,
                "Iteratif (ms)": sum(waktu_it) / repetisi * 1000,
            })
            progress.progress((k + 1) / len(n_list), text=f"Menguji n = {n}")
        progress.empty()

        df_hasil = pd.DataFrame(hasil)
        akhir = df_hasil.iloc[-1]
        rasio = akhir["Rekursif (ms)"] / akhir["Iteratif (ms)"]
        kartu_angka([
            (f"Rekursif · n = {n_max}", f"{akhir['Rekursif (ms)']:.2f} ms", "oranye"),
            (f"Iteratif · n = {n_max}", f"{akhir['Iteratif (ms)']:.2f} ms", "pink"),
            ("Rekursif dibanding iteratif",
             f"{rasio:.0f}× lebih lambat" if rasio >= 1 else f"{1 / rasio:.1f}× lebih cepat", ""),
        ])

        # grafik
        plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#E2E8F0", "axes.labelcolor": "#475569",
                             "xtick.color": "#64748B", "ytick.color": "#64748B"})
        with st.container(border=True, key="panel_grafik"):
            for kolom, skala in zip(st.columns(2, gap="medium"), ["linear", "log"]):
                fig, ax = plt.subplots(figsize=(6, 4.2))
                ax.plot(df_hasil["n"], df_hasil["Rekursif (ms)"], marker="o", ms=5, lw=2,
                        color=WARNA_REK, label="Rekursif")
                ax.plot(df_hasil["n"], df_hasil["Iteratif (ms)"], marker="s", ms=5, lw=2,
                        color=WARNA_IT, label="Iteratif (DP)")
                ax.set_yscale(skala)
                ax.set_xticks(df_hasil["n"])
                ax.set_xlabel("Jumlah destinasi (n)")
                ax.set_ylabel("Running time (ms)")
                ax.set_title(f"Skala {skala}", loc="left", fontsize=12, color="#0F172A", fontweight="bold", pad=12)
                ax.grid(True, color="#F1F5F9", lw=0.8)
                ax.set_axisbelow(True)
                ax.tick_params(which="both", length=0)
                ax.spines[["top", "right"]].set_visible(False)
                ax.legend(frameon=False, labelcolor="#475569")
                fig.tight_layout()
                kolom.pyplot(fig)
                plt.close(fig)

        with st.expander("Lihat tabel hasil"):
            st.dataframe(df_hasil.round(4), width="stretch", hide_index=True)

    with st.expander("Tentang kompleksitas"):
        st.markdown(
            "- **Rekursif, O(2ⁿ).** Setiap destinasi bercabang menjadi dua pemanggilan: diambil atau tidak.\n"
            "- **Iteratif (DP), O(n·W).** Tabel berukuran (n+1) × (W+1) diisi satu kali, "
            "sehingga tiap submasalah hanya dihitung sekali.\n\n"
            "Pada data nyata, versi rekursif sedikit lebih cepat dari batas teoretisnya karena cabang "
            "dengan harga melebihi sisa anggaran langsung terpangkas."
        )

# footer
tampilkan(
    f'<div class="kaki"><span>Dataset: Indonesia Tourism Destination (Kaggle)</span>'
    f'<a href="{GITHUB_URL}" target="_blank">Source code di GitHub →</a></div>'
)
