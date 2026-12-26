import html
import math
import time

import altair as alt
import pandas as pd
import streamlit as st

from knapsack import knapsack_iteratif, knapsack_rekursif

st.set_page_config(page_title="Knapsack Wisata", page_icon="🧭", layout="wide")

GITHUB_URL = "https://github.com/noval110/knapsack-wisata-aka"
MERAH = "#D13A40"
HITAM = "#111111"
PRESET_ANGGARAN = [50_000, 100_000, 250_000, 500_000]

# gaya
st.markdown(
    """
<style>
:root {
    --hitam: #111111; --teks: #555555; --redup: #6E6E6E; --garis: #E4E4E0; --garis-tombol: #DADAD5;
    --badge: #F0F0EC; --merah: #D13A40; --merah-teks: #C0353B; --merah-muda: #FF8A7A;
    --mono: 'JetBrains Mono', monospace;
}
[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"], #MainMenu, footer,
[data-testid="stHeaderActionElements"], [data-testid="stSliderThumbValue"], [data-testid="stSliderTickBar"] {display: none;}
[data-testid="stMainBlockContainer"] {max-width: 1248px; padding: 1.5rem 1.5rem 2.5rem;}
.stMarkdown [data-testid="stMarkdownContainer"] {margin-bottom: 0;}
.kartu {background: #FFFFFF; border: 1px solid var(--garis); border-radius: 20px; padding: 1.5rem;}
.stMarkdown .kartu > h3 {margin: 0 0 0.6rem; padding: 0; font-size: 1.5rem; font-weight: 700; letter-spacing: -0.02em;}
.label {font-family: var(--mono); font-size: 0.72rem; font-weight: 500; letter-spacing: 0.13em; text-transform: uppercase; color: var(--redup);}
.stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {padding: 0; margin: 0; color: var(--hitam);}

/* navbar */
.navbar {display: flex; justify-content: space-between; align-items: center;}
.merek {display: flex; align-items: center; gap: 0.7rem; font-size: 1.1rem; font-weight: 800; letter-spacing: -0.02em;}
.logo {width: 40px; height: 40px; border-radius: 10px; background: var(--hitam); color: #FFFFFF; display: grid; place-items: center;}
.stMarkdown a.pill {
    display: inline-flex; align-items: center; min-height: 40px; padding: 0 1.1rem; border-radius: 999px;
    background: #FFFFFF; border: 1px solid var(--garis-tombol); color: var(--hitam); font-weight: 600; font-size: 0.9rem; text-decoration: none;
}
.stMarkdown a.pill:hover {border-color: var(--hitam);}

/* hero */
.hero {display: grid; grid-template-columns: 1fr 340px; padding: 0;}
.hero-kiri {padding: 2.5rem;}
.stMarkdown .hero h1 {font-size: 3.75rem; font-weight: 800; line-height: 1.02; letter-spacing: -0.035em; margin: 1.1rem 0;}
.hero p {font-size: 1.05rem; line-height: 1.6; color: var(--teks); max-width: 560px; margin: 0;}
.hero-kanan {border-left: 1px solid var(--garis); padding: 2.5rem 2rem; display: grid; grid-template-columns: 1fr 1fr; gap: 1.75rem 1rem; align-content: center;}
.hero-kanan b {display: block; margin-top: 0.35rem; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em;}
.hero-kanan b.merah {color: var(--merah-teks);}
.tim {font-family: var(--mono); font-size: 0.75rem; color: var(--redup); text-align: right; line-height: 1.6;}

/* tombol pilihan */
[data-testid="stButtonGroup"] button {min-height: 40px; border-radius: 999px; padding: 0 1rem; font-weight: 600;}
[data-testid="stButtonGroup"] button p {font-size: 0.9rem;}
[data-testid="stButtonGroup"] > div {flex-wrap: wrap; overflow: visible; gap: 0.5rem;}
[data-testid="stButtonGroup"] button[data-variant] {background: #FFFFFF; border: 1px solid var(--garis-tombol); color: var(--hitam); box-shadow: none;}
[data-testid="stButtonGroup"] button[data-variant]:hover {border-color: var(--hitam); color: var(--hitam); background: #FFFFFF;}
[data-testid="stButtonGroup"] button[data-variant][aria-checked="true"], [data-testid="stButtonGroup"] button[data-variant][aria-pressed="true"] {background: var(--hitam); border-color: var(--hitam); color: #FFFFFF;}
[data-testid="stButtonGroup"] button[data-variant][aria-checked="true"] p, [data-testid="stButtonGroup"] button[data-variant][aria-pressed="true"] p {color: #FFFFFF;}
[data-testid="stButtonGroup"] code {background: none; padding: 0; margin-left: 0.2rem; color: inherit; opacity: 0.75; font-size: 0.75rem;}
.st-key-menu [role="radiogroup"] {background: #FFFFFF; border: 1px solid var(--garis); border-radius: 999px; padding: 4px; gap: 4px; width: fit-content; flex-wrap: nowrap;}
.st-key-menu button[data-variant] {border: 0; border-radius: 999px; padding: 0 1.25rem;}
.st-key-menu button[data-variant]:hover {background: #F0F0EC;}
.st-key-preset button p {font-family: var(--mono); font-size: 0.8rem;}
.stButton button {min-height: 44px; border-radius: 999px; padding: 0 1.4rem; font-weight: 600;}
.stButton button[kind="secondary"] {background: #FFFFFF; border-color: var(--garis-tombol);}
.stButton button[kind="secondary"]:hover {border-color: var(--hitam); color: var(--hitam);}

/* panel */
[class*="st-key-panel"] {background: #FFFFFF; border: 1px solid var(--garis); border-radius: 20px; padding: 1.5rem;}
.langkah {display: flex; align-items: center; gap: 0.6rem; font-size: 1.375rem; font-weight: 700; letter-spacing: -0.02em; margin-bottom: 0.9rem;}
.langkah span {font-family: var(--mono); font-size: 0.75rem; background: var(--hitam); color: #FFFFFF; border-radius: 6px; padding: 0.15rem 0.45rem; letter-spacing: 0;}
.langkah small {font-size: 1rem; font-weight: 400; color: var(--redup);}
.anggaran {font-size: 2.5rem; font-weight: 800; letter-spacing: -0.035em; line-height: 1;}
.keterangan {font-size: 0.875rem; color: var(--redup); line-height: 1.5;}
.atur {display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; font-weight: 600;}
.atur b {font-size: 1.6rem; font-weight: 800; letter-spacing: -0.03em;}
[data-testid="stExpander"] details {background: #FFFFFF; border: 1px solid var(--garis); border-radius: 20px;}
[data-testid="stExpander"] summary p {font-weight: 700;}

/* tiket */
.tiket {background: var(--hitam); color: #FFFFFF; border-radius: 20px; padding: 1.5rem;}
.tiket-atas {display: flex; justify-content: space-between; flex-wrap: wrap; gap: 0.5rem; font-size: 0.8rem; color: #BDBDBD;}
.tiket-atas .label {color: #FFFFFF;}
.tiket-angka {display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin: 1.4rem 0 1.5rem;}
.tiket-angka div {font-size: 0.875rem; color: #BDBDBD;}
.tiket-angka b {display: block; margin-top: 0.3rem; font-size: 2.5rem; font-weight: 800; letter-spacing: -0.035em; line-height: 1.1; color: #FFFFFF;}
.tiket-angka b.aksen {color: var(--merah-muda);}
.tiket-bar {display: flex; justify-content: space-between;}
.tiket-bar .label {color: #BDBDBD;}
.track {height: 8px; border-radius: 999px; background: #333333; margin-top: 0.6rem; overflow: hidden;}
.track div {height: 100%; border-radius: 999px; background: #FFFFFF;}

/* judul bagian */
.judul-bagian {display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 0.5rem; padding-top: 1rem;}
.stMarkdown .judul-bagian h2 {font-size: 2.125rem; font-weight: 800; letter-spacing: -0.035em;}
.judul-bagian div {font-size: 0.875rem; color: var(--teks);}

/* kartu destinasi */
.grid-destinasi {display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem;}
.destinasi {display: flex; flex-direction: column; background: #FFFFFF; border: 1px solid var(--garis); border-radius: 20px; padding: 1.25rem 1.25rem 0;}
.destinasi .atas, .destinasi .bawah {display: flex; justify-content: space-between; align-items: center;}
.badge {background: var(--badge); color: #333333; border-radius: 6px; padding: 0.2rem 0.5rem; font-size: 0.7rem; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase;}
.nomor {font-family: var(--mono); font-size: 0.8rem; color: var(--redup);}
.destinasi h3 {font-size: 1.19rem; font-weight: 700; letter-spacing: -0.015em; line-height: 1.3; margin: 0.8rem 0 0.45rem;}
.stMarkdown .destinasi h3 {font-size: 1.19rem; margin: 0.8rem 0 0.45rem;}
.destinasi p {font-size: 0.9rem; line-height: 1.55; color: var(--teks); margin: 0 0 1rem; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;}
.destinasi .bawah {margin: auto -1.25rem 0; padding: 0.9rem 1.25rem; border-top: 1px solid #EEEEEA; font-weight: 700;}
.harga {font-family: var(--mono); font-weight: 500;}
.catatan {font-size: 0.875rem; color: var(--redup);}

/* algoritma */
.rute {display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;}
.rute .kartu {display: flex; flex-direction: column; gap: 0.9rem;}
.rute .atas {display: flex; justify-content: space-between; align-items: center; gap: 1rem;}
.rute .atas b {font-size: 2.1rem; font-weight: 800; letter-spacing: -0.03em; line-height: 1;}
.rute p {margin: 0; line-height: 1.6;}
.rute-a .label, .rute-a b {color: var(--merah-teks);}
.rute-a b {color: var(--merah);}
.rute-a p {color: var(--teks);}
.rute .rute-b {background: var(--hitam); border-color: var(--hitam); color: #FFFFFF;}
.rute-b .label {color: #FFFFFF;}
.rute-b p {color: #D4D4D4;}
.ringkasan {display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem;}
.ringkasan .kartu b {display: block; font-size: 2.6rem; font-weight: 800; letter-spacing: -0.035em; line-height: 1.1;}
.ringkasan .kartu div {margin-top: 0.4rem; font-size: 0.9rem; color: var(--teks);}
.ringkasan .merah {background: var(--merah); border-color: var(--merah); color: #FFFFFF;}
.ringkasan .merah div {color: #FFFFFF;}
.legenda {display: flex; flex-wrap: wrap; align-items: center; gap: 1.25rem; font-weight: 600; font-size: 0.9rem; min-height: 40px;}
.legenda i {display: inline-block; width: 22px; height: 3px; border-radius: 2px; vertical-align: middle; margin-right: 0.45rem;}
.legenda span.redup {font-weight: 400; color: var(--teks);}
.st-key-skala [data-testid="stButtonGroup"] > div {justify-content: flex-end;}

.kaki {display: flex; justify-content: space-between; flex-wrap: wrap; gap: 0.5rem; margin-top: 1.5rem; padding-top: 1.25rem; border-top: 1px solid var(--garis-tombol); font-size: 0.875rem;}
.stMarkdown .kaki a {color: var(--hitam); font-weight: 700;}

/* tablet dan hp */
@media (max-width: 1000px) {
    .st-key-panel_pilihan [data-testid="stHorizontalBlock"] {flex-direction: column; gap: 1.75rem;}
    .st-key-panel_pilihan [data-testid="stColumn"] {width: 100% !important; flex: 1 1 auto !important;}
}
@media (max-width: 900px) {
    .hero {grid-template-columns: 1fr;}
    .hero-kanan {border-left: 0; border-top: 1px solid var(--garis); grid-template-columns: repeat(4, 1fr); padding: 1.5rem 2.5rem;}
    .grid-destinasi {grid-template-columns: repeat(2, 1fr);}
    .tiket-angka {grid-template-columns: repeat(2, 1fr);}
    .tim {text-align: left;}
}
@media (max-width: 640px) {
    [data-testid="stMainBlockContainer"] {padding: 1rem 1rem 2rem;}
    .hero-kiri {padding: 1.5rem;}
    .stMarkdown .hero h1 {font-size: 2.4rem;}
    .hero-kanan {grid-template-columns: 1fr 1fr; padding: 1.5rem;}
    .grid-destinasi, .rute, .ringkasan {grid-template-columns: 1fr;}
    .tiket-angka b, .ringkasan .kartu b {font-size: 2rem;}
    .stMarkdown .judul-bagian h2 {font-size: 1.75rem;}
    .st-key-skala [data-testid="stButtonGroup"] > div {justify-content: flex-start;}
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


# format angka gaya indonesia
def rupiah(x):
    return "Rp" + f"{int(x):,}".replace(",", ".")


def desimal(x, digit=1):
    return f"{x:,.{digit}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def tampilkan(isi):
    st.markdown(isi, unsafe_allow_html=True)


def judul_bagian(judul, keterangan):
    tampilkan(f'<div class="judul-bagian"><h2>{judul}</h2><div>{keterangan}</div></div>')


# pilihan tunggal tidak boleh kosong
def jaga_pilihan(key):
    if st.session_state[key] is None:
        st.session_state[key] = st.session_state[f"{key}_terakhir"]
    st.session_state[f"{key}_terakhir"] = st.session_state[key]


def pilih_preset():
    if st.session_state.preset is not None:
        st.session_state.budget = st.session_state.preset


def kartu_destinasi(df):
    isi = ""
    for i, r in enumerate(df.itertuples(), start=1):
        deskripsi = " ".join(str(r.Description).replace("\\n", " ").split())
        isi += (
            f'<div class="destinasi">'
            f'<div class="atas"><span class="badge">{html.escape(r.Category)}</span><span class="nomor">#{i:02d}</span></div>'
            f'<h3>{html.escape(r.Place_Name)}</h3>'
            f'<p>{html.escape(deskripsi)}</p>'
            f'<div class="bawah"><span class="harga">{rupiah(r.Price)}</span><span>★ {desimal(r.Rating)}</span></div>'
            f'</div>'
        )
    tampilkan(f'<div class="grid-destinasi">{isi}</div>')


def jalankan_pengujian(n_max, W_uji, repetisi):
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
    return pd.DataFrame(hasil)


def grafik(df_hasil, skala, titik_potong):
    panjang = df_hasil.melt("n", var_name="Versi", value_name="ms")
    panjang["Versi"] = panjang["Versi"].str.replace(" (ms)", "", regex=False).str.replace("Iteratif", "Iteratif (DP)")
    panjang["Rekursif"] = panjang["n"].map(df_hasil.set_index("n")["Rekursif (ms)"].map(lambda x: f"{desimal(x, 3)} ms"))
    panjang["Iteratif"] = panjang["n"].map(df_hasil.set_index("n")["Iteratif (ms)"].map(lambda x: f"{desimal(x, 3)} ms"))

    warna = alt.Color("Versi:N", scale=alt.Scale(domain=["Rekursif", "Iteratif (DP)"], range=[MERAH, HITAM]), legend=None)
    sumbu_y = alt.Y("ms:Q", title=None, scale=alt.Scale(type="log" if skala == "Logaritmik" else "linear"),
                    axis=alt.Axis(tickCount=6, labelExpr="replace(format(datum.value, '~r'), '.', ',')"))
    sumbu_x = alt.X("n:Q", title="Jumlah destinasi (n)",
                    scale=alt.Scale(domain=[int(df_hasil["n"].min()), int(df_hasil["n"].max())], zero=False, nice=False, padding=12),
                    axis=alt.Axis(values=df_hasil["n"].tolist(), format="d", grid=False))
    dasar = alt.Chart(panjang).encode(x=sumbu_x, y=sumbu_y, color=warna)
    lapisan = [
        dasar.mark_line(strokeWidth=3),
        dasar.mark_point(filled=True, fill="#FFFFFF", size=70, strokeWidth=2.5, opacity=1).encode(
            stroke=warna, tooltip=[alt.Tooltip("n:Q", title="n"), "Rekursif:N", "Iteratif:N"]
        ),
    ]
    if titik_potong is not None:
        garis = pd.DataFrame({"n": [titik_potong], "label": [f"titik potong ≈ n {titik_potong}"]})
        dasar_garis = alt.Chart(garis).encode(x="n:Q")
        lapisan.insert(0, dasar_garis.mark_rule(strokeDash=[5, 4], color=HITAM, strokeWidth=1.2))
        lapisan.append(dasar_garis.mark_text(align="left", dx=6, dy=4, baseline="top", font="JetBrains Mono",
                                             fontSize=11, color=HITAM).encode(text="label:N", y=alt.value(0)))

    return (
        alt.layer(*lapisan)
        .properties(height=380, background="#FFFFFF")
        .configure_view(stroke=None, fill="#FFFFFF")
        .configure_axis(labelFont="JetBrains Mono", labelFontSize=11, labelColor="#555555", titleFont="Inter",
                        titleFontSize=13, titleFontWeight=500, titleColor="#555555", gridColor="#EDEDEA",
                        domainColor="#DADAD5", tickColor="#DADAD5")
        .configure_axisY(domain=False, ticks=False, labelPadding=8)
    )


data = load_data()
jumlah_per_kota = data["City"].value_counts().sort_index()
daftar_kota = jumlah_per_kota.index.tolist()

# nilai awal
for key, nilai in {"menu": "Cari Rekomendasi", "kota": daftar_kota[0], "budget": 100_000}.items():
    st.session_state.setdefault(key, nilai)
    st.session_state.setdefault(f"{key}_terakhir", nilai)

# navbar
tampilkan(
    f'<div class="navbar"><div class="merek"><span class="logo">K</span>Knapsack Wisata</div>'
    f'<a class="pill" href="{GITHUB_URL}" target="_blank">GitHub ↗</a></div>'
)

# hero
tampilkan(
    f'<div class="kartu hero"><div class="hero-kiri">'
    f'<div class="label">Tugas Besar · Analisis Kompleksitas Algoritma</div>'
    f'<h1>Liburan maksimal, anggaran tetap aman.</h1>'
    f'<p>Pilih kota dan anggaranmu. Kami carikan kombinasi destinasi dengan total rating tertinggi pakai algoritma 0/1 Knapsack.</p>'
    f'</div><div class="hero-kanan">'
    f'<div><span class="label">Destinasi</span><b>{len(data)}</b></div>'
    f'<div><span class="label">Kota</span><b>{len(daftar_kota)}</b></div>'
    f'<div><span class="label">Rekursif</span><b class="merah">O(2ⁿ)</b></div>'
    f'<div><span class="label">Iteratif</span><b>O(n·W)</b></div>'
    f'</div></div>'
)

# navigasi
kiri, kanan = st.columns([1, 1], vertical_alignment="center")
with kiri:
    menu = st.segmented_control(
        "Menu", ["Cari Rekomendasi", "Bandingkan Algoritma"], key="menu",
        on_change=jaga_pilihan, args=("menu",), label_visibility="collapsed",
    )
kanan.markdown(
    '<div class="tim">S1IF-13-04 · Akhmad Noval Annur · Satriya Wahyu Prakoso · Zhafif Yusuf Al-Amin</div>',
    unsafe_allow_html=True,
)

# tab rekomendasi
if menu == "Cari Rekomendasi":
    with st.container(key="panel_pilihan"):
        k1, k2, k3 = st.columns(3, gap="large")
        with k1:
            tampilkan('<div class="langkah"><span>01</span>Pilih kota</div>')
            kota = st.pills(
                "Kota", daftar_kota, key="kota", format_func=lambda k: f"{k} `{jumlah_per_kota[k]}`",
                on_change=jaga_pilihan, args=("kota",), label_visibility="collapsed",
            )
        with k2:
            tampilkan(f'<div class="langkah"><span>02</span>Atur anggaran</div>'
                      f'<div class="anggaran">{rupiah(st.session_state.budget)}</div>')
            budget = st.slider("Anggaran", 10_000, 1_000_000, step=5_000, key="budget", label_visibility="collapsed")
            st.session_state.preset = budget if budget in PRESET_ANGGARAN else None
            st.pills(
                "Preset anggaran", PRESET_ANGGARAN, key="preset", format_func=lambda x: f"Rp{x // 1000}rb",
                on_change=pilih_preset, label_visibility="collapsed",
            )
        with k3:
            tampilkan('<div class="langkah"><span>03</span>Kategori <small>(opsional)</small></div>')
            sub_kota = data[data["City"] == kota]
            kategori = st.pills(
                "Kategori", sorted(sub_kota["Category"].unique()), selection_mode="multi",
                key=f"kategori_{kota}", label_visibility="collapsed",
            )
            tampilkan('<div class="keterangan">Tidak dipilih = semua kategori.</div>')

    sub = sub_kota if not kategori else sub_kota[sub_kota["Category"].isin(kategori)]
    sub = sub.reset_index(drop=True)
    W = int(budget // 1000)
    total_rating, idx = knapsack_iteratif(sub["Price_k"].tolist(), sub["Rating"].tolist(), W)
    pilih = sub.iloc[idx].sort_values("Rating", ascending=False)
    total_biaya = int(pilih["Price"].sum())
    terpakai = total_biaya / budget * 100

    # tiket liburan
    tampilkan(
        f'<div class="tiket"><div class="tiket-atas"><span class="label">Tiket liburanmu · {html.escape(kota)}</span>'
        f'<span>Hasil diperbarui otomatis saat pilihan berubah</span></div>'
        f'<div class="tiket-angka">'
        f'<div>Destinasi terpilih<b>{len(pilih)}</b></div>'
        f'<div>Total biaya<b>{rupiah(total_biaya)}</b></div>'
        f'<div>Sisa anggaran<b>{rupiah(budget - total_biaya)}</b></div>'
        f'<div>Total rating<b class="aksen">{desimal(total_rating)}</b></div></div>'
        f'<div class="tiket-bar"><span class="label">Anggaran terpakai</span><span class="label">{terpakai:.0f}%</span></div>'
        f'<div class="track"><div style="width: {min(terpakai, 100):.1f}%"></div></div></div>'
    )

    if pilih.empty:
        tampilkan(
            '<div class="kartu"><h3>Belum ada destinasi yang muat.</h3>'
            f'<p class="keterangan">Tiket termurah di pilihan ini lebih mahal dari {rupiah(budget)}. '
            'Coba naikkan anggaran atau hapus filter kategori.</p></div>'
        )
    else:
        judul_bagian("Itinerary kamu", "Diurutkan dari rating tertinggi")
        tanda = (kota, budget, tuple(kategori))
        semua = st.session_state.get("tampil_semua") == tanda
        kartu_destinasi(pilih if semua else pilih.head(6))
        if not semua and len(pilih) > 6:
            with st.container(horizontal=True, horizontal_alignment="center"):
                if st.button(f"Tampilkan {len(pilih) - 6} destinasi lainnya"):
                    st.session_state.tampil_semua = tanda
                    st.rerun()

    tampilkan(
        f'<div class="catatan">Dihitung dengan versi iteratif dari {len(sub)} destinasi berbayar di {html.escape(kota)}. '
        'Destinasi gratis tidak dihitung karena tidak memakai anggaran.</div>'
    )

# tab bandingkan algoritma
else:
    tampilkan(
        '<div class="rute">'
        '<div class="kartu rute-a"><div class="atas"><span class="label">Rute A · Rekursif</span><b>O(2ⁿ)</b></div>'
        '<p>Setiap destinasi bercabang dua, diambil atau tidak. Cabangnya berlipat ganda dan submasalah yang sama dihitung berulang kali.</p></div>'
        '<div class="kartu rute-b"><div class="atas"><span class="label">Rute B · Iteratif (DP)</span><b>O(n·W)</b></div>'
        '<p>Tabel (n+1) × (W+1) diisi baris demi baris dengan perulangan, jadi setiap submasalah cukup dihitung satu kali.</p></div>'
        '</div>'
    )

    with st.container(key="panel_pengujian"):
        tampilkan('<div class="langkah"><span>01</span>Atur pengujian</div>')
        k1, k2, k3 = st.columns(3, gap="large")
        with k1:
            tampilkan(f'<div class="atur">Jumlah destinasi maks (n)<b>{st.session_state.get("n_max", 20)}</b></div>')
            n_max = st.slider("Jumlah destinasi maks (n)", 5, 24, 20, key="n_max", label_visibility="collapsed")
            tampilkan('<div class="keterangan">Dibatasi 24 karena rekursif tumbuh eksponensial.</div>')
        with k2:
            tampilkan(f'<div class="atur">Anggaran<b>Rp{st.session_state.get("W_uji", 100)}rb</b></div>')
            W_uji = st.slider("Anggaran (ribu rupiah)", 50, 200, 100, step=10, key="W_uji", label_visibility="collapsed")
            tampilkan('<div class="keterangan">Kapasitas W dalam ribu rupiah.</div>')
        with k3:
            tampilkan(f'<div class="atur">Percobaan per n<b>{st.session_state.get("repetisi", 5)}×</b></div>')
            repetisi = st.slider("Percobaan per n", 1, 10, 5, key="repetisi", label_visibility="collapsed")
            tampilkan('<div class="keterangan">Sampel acak berbeda, waktunya dirata-rata.</div>')
        with st.container(horizontal=True, vertical_alignment="center"):
            uji = st.button("Jalankan pengujian", type="primary")
            tampilkan('<div class="keterangan">Kedua versi selalu memakai sampel destinasi yang sama.</div>')

    if uji:
        st.session_state.pengujian = {
            "hasil": jalankan_pengujian(n_max, W_uji, repetisi), "n_max": n_max, "W": W_uji, "repetisi": repetisi,
        }

    pengujian = st.session_state.get("pengujian")
    if pengujian is None:
        tampilkan(
            '<div class="kartu"><h3>Belum ada hasil.</h3><p class="keterangan">Atur pengujian di atas lalu tekan '
            '<b>Jalankan pengujian</b> untuk membandingkan running time kedua versi.</p></div>'
        )
    else:
        df_hasil = pengujian["hasil"]
        akhir = df_hasil.iloc[-1]
        n_akhir = int(akhir["n"])
        rasio = akhir["Rekursif (ms)"] / akhir["Iteratif (ms)"]
        kalah = df_hasil[df_hasil["Rekursif (ms)"] > df_hasil["Iteratif (ms)"]]
        titik_potong = int(kalah["n"].iloc[0]) if not kalah.empty else None

        judul_bagian(
            "Hasil pengujian",
            f'n = 5 sampai {n_akhir} · anggaran {rupiah(pengujian["W"] * 1000)} · {pengujian["repetisi"]} percobaan',
        )
        if rasio >= 1:
            selisih, arti = f"±{desimal(rasio, 1 if rasio < 10 else 0)}×", f"rekursif lebih lambat di n = {n_akhir}"
        else:
            selisih, arti = f"±{desimal(1 / rasio)}×", f"rekursif masih lebih cepat di n = {n_akhir}"
        potong = (f"n ≈ {titik_potong}", "mulai dari sini rekursif kalah cepat") if titik_potong else (
            "–", f"rekursif belum kalah cepat sampai n = {n_akhir}")
        tampilkan(
            f'<div class="ringkasan">'
            f'<div class="kartu merah"><b>{selisih}</b><div>{arti}</div></div>'
            f'<div class="kartu"><b>{desimal(akhir["Iteratif (ms)"], 2)} ms</b><div>waktu iteratif di n = {n_akhir}</div></div>'
            f'<div class="kartu"><b>{potong[0]}</b><div>{potong[1]}</div></div></div>'
        )

        # grafik
        with st.container(key="panel_grafik"):
            g1, g2 = st.columns([2, 1], vertical_alignment="center")
            g1.markdown(
                f'<div class="legenda"><span><i style="background: {MERAH}"></i>Rekursif</span>'
                f'<span><i style="background: {HITAM}"></i>Iteratif (DP)</span><span class="redup">Running time (ms)</span></div>',
                unsafe_allow_html=True,
            )
            st.session_state.setdefault("skala", "Logaritmik")
            st.session_state.setdefault("skala_terakhir", "Logaritmik")
            with g2:
                skala = st.pills("Skala", ["Linear", "Logaritmik"], key="skala", on_change=jaga_pilihan,
                                 args=("skala",), label_visibility="collapsed")
            st.altair_chart(grafik(df_hasil, skala, titik_potong), width="stretch", theme=None)

        with st.expander("Lihat tabel hasil"):
            st.dataframe(df_hasil.round(4), width="stretch", hide_index=True)
        with st.expander("Kenapa hasilnya begini?"):
            st.markdown(
                "- **Rekursif, O(2ⁿ).** Setiap destinasi bercabang dua: diambil atau tidak. "
                "Jumlah cabang berlipat ganda setiap kali n bertambah satu.\n"
                "- **Iteratif (DP), O(n·W).** Tabel berukuran (n+1) × (W+1) diisi sekali, "
                "jadi tiap submasalah hanya dihitung satu kali.\n\n"
                "Di data nyata, rekursif sedikit di bawah batas O(2ⁿ) karena cabang yang harganya "
                "melebihi sisa anggaran langsung terpangkas."
            )

# footer
tampilkan(
    f'<div class="kaki"><span>Dataset: Indonesia Tourism Destination (Kaggle)</span>'
    f'<a href="{GITHUB_URL}" target="_blank">Source code di GitHub →</a></div>'
)
