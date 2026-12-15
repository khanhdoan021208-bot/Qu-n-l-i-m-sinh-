import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)
  data = {
    "Ho_ten": ["Đoan", "Phúc", "Trần", "Lộc", "Phú",
               "Phú", "Đạt", "Thành", "Hòa", "Điệp"],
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
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"
df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Hệ thống quản lý và thống kê kết quả học tập")
st.subheader("Bảng điểm sinh viên")
bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"}
                     )
st.dataframe(bang_diem, use_container_width=True)
st.subheader("Thống kê kết quả học tập")
diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()
col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Điểm cao nhất", sv_cao_nhat["Tong_ket"])
col3.metric("Điểm thấp nhất", sv_thap_nhat["Tong_ket"])
col4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")
st.write("Sinh viên có điểm cao nhất:",
         sv_cao_nhat["Ho_ten"])
st.write("Sinh viên có điểm thấp nhất:",
         sv_thap_nhat["Ho_ten"])
st.subheader("Tra cứu điểm sinh viên")
ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_sv].iloc[0]
st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên")
ax.set_xlim(0, 10)
st.pyplot(fig)
plt.close(fig)
st.divider()
st.caption("Người thực hiện:Bạch Khánh Đoan")
st.caption("MSSV: 051308000755")
