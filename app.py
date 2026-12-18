import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

# 2. Tạo DataFrame và xử lý dữ liệu
data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 8.5, 7.5, 8.0, 9.5],
    'Giữa kỳ': [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.0, 7.0, 7.5, 9.0],
    'Cuối kỳ': [8.0, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)

# Tính điểm tổng kết
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

# Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# 3. Hiển thị bảng điểm
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Hiển thị thống kê
st.subheader("2. Thống kê kết quả học tập")
diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
so_dat = df[df['Tổng kết'] >= 5].shape[0]

col1, col2 = st.columns(2)
with col1:
    st.info(f"**Điểm trung bình của lớp:** {diem_tb:.2f}")
    st.success(f"**Số sinh viên đạt:** {so_dat} / {len(df)}")
with col2:
    st.write(f"🏆 **Cao nhất:** {sv_max['Họ tên']} ({sv_max['Tổng kết']} điểm)")
    st.write(f"⚠️ **Thấp nhất:** {sv_min['Họ tên']} ({sv_min['Tổng kết']} điểm)")

# 5. Danh sách xổ xuống (Selectbox) chọn sinh viên
st.subheader("3. Tra cứu điểm cá nhân")
selected_sv = st.selectbox("Chọn một sinh viên để xem chi tiết:", df['Họ tên'])
info_sv = df[df['Họ tên'] == selected_sv].iloc[0]

st.write(f"**Kết quả chi tiết của sinh viên {selected_sv}:**")
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", info_sv['Chuyên cần'])
c2.metric("Giữa kỳ", info_sv['Giữa kỳ'])
c3.metric("Cuối kỳ", info_sv['Cuối kỳ'])
c4.metric("Tổng kết", info_sv['Tổng kết'])
c5.metric("Xếp loại", info_sv['Xếp loại'])

# 6. Biểu đồ cột điểm tổng kết
st.subheader("4. Biểu đồ trực quan hóa")
fig, ax = plt.subplots(figsize=(8, 4))
df_sorted = df.iloc[::-1]
ax.barh(df_sorted['Họ tên'], df_sorted['Tổng kết'], color='#4A90E2')
ax.set_title('Biểu đồ điểm tổng kết của 10 sinh viên')
ax.set_xlabel('Điểm tổng kết')
ax.set_xlim(0, 10)
ax.grid(axis='x', linestyle='--', alpha=0.5)
st.pyplot(fig)

# 7. Thông tin người tạo ở cuối trang (cỡ chữ nhỏ)
st.markdown("---")
st.caption("Ứng dụng được tạo bởi: Lê Nguyễn Hữu Thắng - MSSV: 051208003215")
