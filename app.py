import streamlit as st
from pypdf import PdfWriter
import io

# 페이지 설정
st.set_page_config(page_title="Python PDF 병합기", page_icon="📄")

def merge_pdfs(pdf_files):
    merger = PdfWriter()
    for pdf in pdf_files:
        merger.append(pdf)
    
    output = io.BytesIO()
    merger.write(output)
    merger.close()
    return output.getvalue()

def main():
    st.title("📄 PDF 병합 도구 (Python)")
    st.markdown("여러 PDF 파일을 하나로 합쳐보세요. 파일은 서버에 저장되지 않고 메모리에서 처리됩니다.")

    # 1. 파일 업로드
    uploaded_files = st.file_uploader(
        "PDF 파일을 선택하세요", 
        type="pdf", 
        accept_multiple_files=True
    )

    if uploaded_files:
        st.write(f"현재 {len(uploaded_files)}개의 파일이 업로드되었습니다.")

        # 2. 순서 조정 (멀티셀렉트 사용)
        file_names = [f.name for f in uploaded_files]
        order = st.multiselect(
            "병합될 순서대로 파일을 선택하세요 (선택하지 않으면 업로드 순서대로 병합됩니다)",
            options=file_names,
            default=file_names
        )

        # 선택된 순서에 맞춰 파일 객체 리스트 재구성
        ordered_files = []
        for name in order:
            for f in uploaded_files:
                if f.name == name:
                    ordered_files.append(f)
                    break

        # 3. 병합 버튼
        if st.button("PDF 병합 시작", type="primary", use_container_width=True):
            if len(ordered_files) < 2:
                st.warning("병합을 위해 최소 2개 이상의 파일을 선택해 주세요.")
            else:
                with st.spinner("병합 중..."):
                    try:
                        merged_pdf_bytes = merge_pdfs(ordered_files)
                        st.success("병합이 완료되었습니다!")
                        
                        st.download_button(
                            label="병합된 PDF 다운로드",
                            data=merged_pdf_bytes,
                            file_name="merged_document.pdf",
                            mime="application/pdf",
                            use_container_width=True
                        )
                    except Exception as e:
                        st.error(f"오류가 발생했습니다: {e}")

    # 푸터
    st.divider()
    st.caption("Privacy First: 모든 처리는 세션 내 메모리에서 이루어지며 파일은 서버에 저장되지 않습니다.")

if __name__ == "__main__":
    main()
