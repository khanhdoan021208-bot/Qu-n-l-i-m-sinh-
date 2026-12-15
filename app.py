
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)

data = {
    "Ho_ten": ["Doan", "Phuc", "Tran", "Loc", "Phu",
               "Phu", "Dat", "Thanh", "Hoa", "Diep"],
    "Chuyen_can": [8, 9, 7, 8, 9, 6, 8, 7, 9, 10],
    "Giua_ky": [7, 8, 6, 9, 7, 8, 9, 7, 8, 9],
    "Cuoi_ky": [8, 9, 7, 8, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.title("QUAN LY DIEM SINH VIEN")
st.write("He thong quan ly va thong ke ket qua hoc tap")

st.subheader("Bang diem sinh vien")

bang_diem = df.rename(columns={
    "Ho_ten": "Ho ten",
    "Chuyen_can": "Chuyen can",
    "Giua_ky": "Giua ky",
    "Cuoi_ky": "Cuoi ky",
    "Tong_ket": "Tong ket",
    "Xep_loai": "Xep loai"
})

st.dataframe(bang_diem, use_container_width=True)

st.subheader("Thong ke ket qua hoc tap")

diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Diem trung binh", round(diem_tb, 2))
col2.metric("Diem cao nhat", sv_cao_nhat["Tong_ket"])
col3.metric("Diem thap nhat", sv_thap_nhat["Tong_ket"])
col4.metric("So sinh vien dat", so_sv_dat)

st.write("Sinh vien cao nhat:", sv_cao_nhat["Ho_ten"])
st.write("Sinh vien thap nhat:", sv_thap_nhat["Ho_ten"])

st.subheader("Tra cuu diem sinh vien")

ten_sv = st.selectbox("Chon sinh vien:", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Ho ten:", sv["Ho_ten"])
st.write("Diem chuyen can:", sv["Chuyen_can"])
st.write("Diem giua ky:", sv["Giua_ky"])
st.write("Diem cuoi ky:", sv["Cuoi_ky"])
st.write("Diem tong ket:", sv["Tong_ket"])
st.write("Xep loai:", sv["Xep_loai"])

st.subheader("Bieu do diem tong ket")

fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Diem tong ket cua 10 sinh vien")
ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho ten")
ax.set_xlim(0, 10)

st.pyplot(fig)
plt.close(fig)

st.divider()
st.caption("Nguoi thuc hien: Bạch Khánh Đoan")
st.caption("MSSV: 051308000755")

