import streamlit as st
import pandas as pd

st.header("Bài 1 : tạo và thao tác dataframe")

st.subheader('Câu a : tạo dataframe từ dictonary')
students = pd.DataFrame({
  'ID': [1, 2, 3, 4, 5],
  'Name': ['An', 'Bình', 'Chi', 'Dũng', 'Em'],
  'Math': [8.5, 7.0, 9.0, 6.5, 8.0],
  'Physics': [7.5, 8.0, 8.5, 7.0, 9.0]
})
st.dataframe(students)

st.subheader('Câu b : thêm cột "Average"')
students['Average'] = students[['Math', 'Physics']].mean(axis=1)
st.dataframe(students)

st.subheader('Câu c : Thêm một sinh viên mới: ID=6, Name="Phúc", Math=7.5, Physics=8.5')
newstudent = {'ID': 6, 'Name': 'Phúc', 'Math': 7.5, 'Physics': 8.5} 
newstudent['Average'] = (newstudent['Math'] + newstudent['Physics']) / 2
students = students._append(newstudent, ignore_index=True)
st.dataframe(students)

st.header("Bài 2 : Streamlit Application")
st.subheader('Câu a: Hiển thị tiêu đề "Quản lý điểm sinh viên"')
st.title('Quản lý sinh viên')

st.subheader('Câu b :  Hiển thị DataFrame từ Bài 1 dưới 3 dạng: write(), table(), dataframe()')
st.write(students)
st.table(students)
st.dataframe(students)

st.subheader('Câu c :  Tạo biểu đồ cột (bar chart) hiển thị điểm Math của các sinh viên')
st.bar_chart(students, x='Name', y='Math')

st.header("Bài 3 : Data Cleaning và Analysis")
st.subheader('a, Làm sạch dữ liệu:')
students.dropna()
students.drop_duplicates()
st.write(students)

st.subheader('b, Thống kê dữ liệu: Tính toán thống kê:')
mathmax = students['Math'].max()
mathmin = students['Math'].min()
st.write(f"Điểm toán cao nhất: {mathmax}")
st.write(f"Điểm toán thấp nhất: {mathmin}")
avr = students['Physics'].mean()
st.write(f"Điểm vật lý trung bình: {round(avr,2)}")
count = len(students[students['Math']>=8.0])
st.write(f"Số lượng sinh viên có điểm toán >= 8.0: {count} sinh viên")

st.header("Bài 4 : Advanced Data Operations")
st.subheader('a, Chuyển đổi kiểu dữ liệu cột Math và Physics thành float')
students['Math'] = students['Math'].astype(float)
students['Physics'] = students['Physics'].astype(float)
st.write(students.dtypes)

st.subheader('b, Tạo cột Grade dựa trên điểm trung bình')
def grade(score):
    if score >= 9.0:
        return 'Xuất sắc'
    elif score >= 8.0:
        return 'Giỏi'
    elif score >= 7.0:
        return 'Khá'
    else:
        return 'Trung bình'

students['Grade'] = students['Average'].apply(grade)
st.dataframe(students)

st.subheader('c, Sử dụng describe() để tạo bảng thống kê và đặt lại tên cho các chỉ số thành tiếng Việt')
desc = students.describe()
desc.index =['Tổng số', 'Trung bình', 'Độ lệch chuẩn', 'Tối thiểu', 'Phân vị 25%', 'Trung vị', 'Phân vị 75%', 'Tối đa']
st.dataframe(desc)