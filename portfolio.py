import streamlit as st
st.set_page_config(page_title="Digital Portfolio - Phạm Hùng Thái", page_icon="💼", layout="centered")
st.sidebar.title("Điều hướng")
page = st.sidebar.radio("Chọn trang xem:", ["Trang Giới thiệu", "Trang Dự án (Bài 1 - 6)", "Trang Tổng kết"])
st.sidebar.markdown("---")
st.sidebar.info("""
**Thông tin sinh viên:**
- SV: Phạm Hùng Thái
- MSV: 2521107
- Lớp: VNU1001_E252017
""")
if page == "Trang Giới thiệu":
    st.title("💼 DIGITAL PORTFOLIO")
    st.subheader("Môn học: Nhập môn Công nghệ số và Ứng dụng Trí tuệ nhân tạo")
    col1, col2 = st.columns([1, 2])
    with col1:
        # Bạn có thể thay link ảnh đại diện của bạn vào đây
        st.image("https://photos.app.goo.gl/U2zQ8KBRxZAeXr6F6", caption="Sinh viên Phạm Hùng Thái")
    with col2:
        st.markdown("### Thông tin cá nhân")
        st.write("**Họ và tên:** Phạm Hùng Thái")
        st.write("**Mã số sinh viên:** 2521107")
        st.write("**Lớp học phần:** VNU1001_E252017")
        st.write("**Sở thích:** Tìm hiểu công nghệ mới, lập trình và đọc sách khoa học.")
    st.write("---")
    st.markdown("### 🎯 Mục tiêu học tập & Định hướng phát triển")
    st.write("- **Mục tiêu ngắn hạn:** Nắm vững các công cụ công nghệ số cơ bản, hiểu bản chất hoạt động của AI và cách viết prompt hiệu quả để tối ưu hóa việc tự học.")
    st.write("- **Định hướng tương lai:** Ứng dụng thành thạo tư duy dữ liệu và các công cụ trí tuệ nhân tạo vào chuyên ngành học để tăng hiệu suất nghiên cứu và làm việc thực tế.")
    st.markdown("### 📌 Mục tiêu của Portfolio này")
    st.write("> *“Tổng hợp, hệ thống hóa và trình bày một cách khoa học các kết quả bài tập đã thực hiện; minh chứng cho năng lực ứng dụng công nghệ số và AI của bản thân trong suốt học kỳ.”*")
elif page == "Trang Dự án (Bài 1 - 6)":
    st.title("📂 Danh Sách Bài Tập Thành Phần")
    st.write("Dưới đây là quy trình thực hiện và kết quả của 6 bài tập cốt lõi.")
    with st.expander("Bài 1 - Thao tác cơ bản với tệp tin và thư mục (Mục 1.4)"):
        st.markdown("#### **Mục tiêu:** Thiết lập cấu trúc lưu trữ dữ liệu khoa học, tối ưu.")
        st.markdown("**Quá trình thực hiện:**")
        st.write("Xây dựng cây thư mục học tập theo dạng phân cấp từ môn học lớn đến các thư mục bài tập nhỏ. Áp dụng quy tắc đặt tên tệp không dấu, kết nối bằng dấu gạch dưới và bao gồm ngày tháng (Ví dụ: `20260605_BaiTap1_TinHoc.docx`).")
        st.image("https://via.placeholder.com/600x200", caption="Minh họa: Cấu trúc cây thư mục tối ưu đã thiết lập")
        st.download_button(label="📄 Tải về sơ đồ cấu trúc thư mục (PDF)", data="Dữ liệu giả lập", file_name="Bai1_CauTrucThuMuc.pdf")
    with st.expander("Bài 2 - Tìm kiếm và đánh giá thông tin học thuật (Mục 2.4)"):
        st.markdown("#### **Mục tiêu:** Khai thác tài liệu nghiên cứu chuẩn xác bằng toán tử nâng cao.")
        st.markdown("**Quá trình thực hiện:**")
        st.write("Sử dụng các toán tử như `site:edu.vn`, `filetype:pdf`, và `\"...\"` trên Google Scholar để lọc các bài báo khoa học uy tín về chủ đề chuyển đổi số.")
        st.markdown("**Bảng đánh giá nguồn tin (CRAAP Test):**")
        st.table({
            "Tiêu chí": ["Tính cập nhật (Currency)", "Tính phù hợp (Relevance)", "Độ chính xác (Accuracy)", "Tính thẩm quyền (Authority)"],
            "Đánh giá": ["Tài liệu xuất bản trong 3 năm gần đây", "Đáp ứng trực tiếp câu hỏi nghiên cứu", "Có số liệu minh chứng và trích dẫn rõ ràng", "Tác giả là chuyên gia thuộc viện nghiên cứu uy tín"]
        })
    with st.expander("Bài 3 - Viết Prompt hiệu quả cho các tác vụ học tập (Mục 3.4)"):
        st.markdown("#### **Mục tiêu:** Ứng dụng kỹ thuật Prompt Engineering để tối ưu kết quả từ AI.")
        st.markdown("**Bảng so sánh kết quả Prompt:**")
        col1, col2 = st.columns(2)
        with col1:
            st.error("**Prompt ban đầu (Chưa cải tiến)**")
            st.caption("“Tóm tắt cho tôi chương 1 sách công nghệ số.”")
            st.warning("👉 *Kết quả AI:* Trả về chung chung, quá dài dòng và không đúng trọng tâm bài học.")
        with col2:
            st.success("**Prompt cải tiến (Áp dụng bối cảnh + Vai trò)**")
            st.caption("“Với vai trò là giảng viên CNTT, hãy tóm tắt chương 1 dưới dạng 5 mục bullet point ngắn gọn, tập trung vào định nghĩa hạ tầng số cho sinh viên năm nhất.”")
            st.info("👉 *Kết quả AI:* Cấu trúc rõ ràng, đúng trọng tâm, dễ ghi nhớ.")
    with st.expander("Bài 4 - Sử dụng công cụ hợp tác trực tuyến cho dự án nhóm (Mục 4.4)"):
        st.markdown("#### **Mục tiêu:** Quản lý và phối hợp làm việc nhóm hiệu quả trên không gian số.")
        st.markdown("**Quá trình thực hiện:**")
        st.write("Sử dụng công cụ Trello/Notion để lập kế hoạch, phân chia công việc (Task) cho các thành viên và theo tiến độ (To Do, In Progress, Done). Kết hợp Google Docs để cùng biên tập tài liệu theo thời gian thực.")
        st.image("https://via.placeholder.com/600x250", caption="Minh họa: Giao diện bảng Kanban quản lý tiến độ nhóm")
    with st.expander("Bài 5 - Sử dụng AI tạo sinh để hỗ trợ sáng tạo nội dung (Mục 5.4)"):
        st.markdown("#### **Mục tiêu:** Ứng dụng AI tạo hình ảnh và văn bản để truyền thông nội dung số.")
        st.markdown("**Sản phẩm hoàn thiện:**")
        st.write("Sử dụng ChatGPT để lên ý tưởng kịch bản và áp dụng Canva AI / Midjourney để thiết kế ấn phẩm truyền thông về chủ đề 'An toàn thông tin'.")
        st.image("https://via.placeholder.com/400x300", caption="Sản phẩm truyền thông số được hỗ trợ thiết kế bởi AI")
    with st.expander("Bài 6 - Sử dụng AI có trách nhiệm trong học tập và nghiên cứu (Mục 6.4)"):
        st.markdown("#### **Mục tiêu:** Xây dựng bộ nguyên tắc đạo đức cá nhân tránh vi phạm liêm chính học thuật.")
        st.markdown("**Bộ nguyên tắc cá nhân của sinh viên Phạm Hùng Thái:**")
        st.write("1. **Luôn kiểm chứng:** Không sử dụng trực tiếp thông tin AI cung cấp mà không qua đối chiếu lại với các nguồn học thuật uy tín.")
        st.write("2. **Trích dẫn minh bạch:** Ghi rõ phần nội dung hoặc ý tưởng nào trong bài nghiên cứu có sự hỗ trợ gợi ý từ các mô hình AI lớn.")
        st.write("3. **Không đạo văn:** Tuyệt đối không sao chép nguyên văn (Copy-paste) phản hồi của AI để biến thành bài làm của bản thân.")
elif page == "Trang Tổng kết":
    st.title("🏁 Tổng Kết & Đánh Giá Bản Thân")
    st.markdown("### 📝 Trải nghiệm và cảm nhận cá nhân")
    st.write("Quá trình xây dựng Digital Portfolio này giúp em có cơ hội nhìn nhận lại toàn bộ hành trình học tập môn Nhập môn Công nghệ số và AI. Việc tự tay hệ thống các bài tập giúp kiến thức được khắc sâu hơn thay vì chỉ học lý thuyết suông.")
    st.markdown("### 💡 Kiến thức & Kỹ năng quan trọng nhất đã tích lũy")
    st.write("- **Tư duy Prompt Engineering:** Biết cách làm việc và 'ra lệnh' cho AI một cách thông minh để phục vụ hiệu quả cho việc học tập.")
    st.write("- **Kỹ năng cộng tác số:** Thành thạo các nền tảng đám mây và công cụ quản lý dự án trực tuyến.")
    st.markdown("### 🔥 Thách thức & Tâm đắc")
    st.write("- **Tâm đắc nhất:** Việc ứng dụng AI tối ưu hóa thời gian tìm kiếm tài liệu học thuật ở Bài tập 2.")
    st.write("- **Thách thức:** Việc chọn lọc, biên tập hình ảnh minh họa sao cho trực quan, chuyên nghiệp và kiểm soát tốt tính liêm chính học thuật khi sử dụng các công cụ AI hỗ trợ sáng tạo nội dung.")