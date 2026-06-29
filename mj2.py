import streamlit as st
import pandas as pd
import io

# 1. 페이지 레이아웃 및 환경 설정
st.set_page_config(layout="wide", page_title="선박 사양서 비교 시스템 - UI Prototype")

# 2. 메인 헤더 및 명언 배너
st.title("🚢 선박 사양서(Specification) 비교 시스템")
st.markdown("### 💡 세상에 똑같은 배는 없다")
st.write("선장 설계 및 영업 설계 부서에서 호선 간 스펙 차이를 한눈에 파악하기 위한 정밀 진단 툴입니다.")
st.markdown("---")

# 3. 사이드바 구성 (카테고리 제어 및 로직 안내)
st.sidebar.header("📋 카테고리 제어 센터")
selected_category = st.sidebar.selectbox(
    "대조할 사양 카테고리를 선택하세요", 
    [
        "GENERAL (복합 추출)", 
        "DECK MACHINERY (단순 추출)", 
        "LIFE BOAT (단순 추출)", 
        "CRANE (단순 추출)"
    ]
)

st.sidebar.markdown("---")
st.sidebar.subheader("🔍 현재 작동 중인 추출 로직 안내")

# 선택된 카테고리에 따라 사이드바 안내 텍스트 변경
if "GENERAL" in selected_category:
    st.sidebar.info(
        "**복합 추출(Complex) 로직 구동 예정**\n\n"
        "1. `Grease nipples` ➡️ 문단 검색 후 **PIN** 또는 **BALL** 추출\n"
        "2. `IDENTIFICATION` ➡️ 문단 검색 후 **starboard/port side** 방향성 추출\n"
        "3. `Classification` ➡️ 문서 전체에서 **LR, DNV, ABS** 선급 명칭 검색"
    )
else:
    st.sidebar.success(
        "**단순 추출(Simple) 로직 구동 예정**\n\n"
        "지정된 핵심 키워드(예: WINCH, LIFEBOAT, CRANE 등)가 포함된 문단 전체를 통째로 긁어와 대조 매트릭스를 생성합니다."
    )

# 4. 메인 화면: 3개 컬럼 파일 업로더 가상 배치
col1, col2, col3 = st.columns(3)
with col1:
    st.subheader("1. 진행 호선 (기준)")
    st.file_uploader("진행 호선 사양서 PDF 업로드", type=["pdf"], key="file_base")
with col2:
    st.subheader("2. 유사/실적 호선 #1")
    st.file_uploader("실적 호선 #1 사양서 PDF 업로드", type=["pdf"], key="file_comp1")
with col3:
    st.subheader("3. 유사/실적 호선 #2")
    st.file_uploader("실적 호선 #2 사양서 PDF 업로드", type=["pdf"], key="file_comp2")

st.markdown("<br>", unsafe_allow_html=True)

# 5. 가상 배너 플레이스홀더 (ship_banner.jpg 미존재 시 대안 화면)
st.markdown("""
    <div style="background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%); padding: 25px; text-align: center; border-radius: 8px; color: white; font-weight: bold; font-size: 16px;">
        ⚓ Marine Outfitting Design & Engineering Specification Comparison Matrix (UI Preview)
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 6. [추가] 사양비교 시작 버튼 배치 (가로 꽉 차게 설정)
start_button = st.button("🚀 사양서 비교 시작", use_container_width=True)

st.markdown("---")

# 7. 버튼 클릭 이벤트 제어 및 결과 출력
if start_button:
    # 버튼을 누르면 스피너(로딩 애니메이션)가 잠깐 돌며 시각적 효과를 줍니다.
    with st.spinner("사양서 비교 매트릭스를 구성하는 중입니다..."):
        st.subheader(f"📊 {selected_category} 스펙 대조 분석 매트릭스 (결과 화면)")

        # 가상 데이터 주입 및 하이라이트 스타일 예시
        if "GENERAL" in selected_category:
            sample_data = [
                {
                    "항목 타이틀": "Grease nipples",
                    "진행 호선 (기준)": "BALL type grease nipples shall be provided for outfitting gears.",
                    "유사/실적 호선 #1": "BALL type grease nipples shall be provided for outfitting gears.",
                    "유사/실적 호선 #2": "<mark style='background-color: #ffff00; color: #ff0000; font-weight: bold;'>PIN</mark> type grease nipples shall be applied according to owner's comments."
                },
                {
                    "항목 타이틀": "IDENTIFICATION OF EQUIPMENT",
                    "진행 호선 (기준)": "The number system for equipment shall be from starboard side to port side.",
                    "유사/실적 호선 #1": "The number system for equipment shall be from <mark style='background-color: #ffff00; color: #ff0000; font-weight: bold;'>port side to starboard side</mark>.",
                    "유사/실적 호선 #2": "The number system for equipment shall be from starboard side to port side."
                },
                {
                    "항목 타이틀": "Classification society",
                    "진행 호선 (기준)": "DNV",
                    "유사/실적 호선 #1": "<mark style='background-color: #ffff00; color: #ff0000; font-weight: bold;'>LR</mark>",
                    "유사/실적 호선 #2": "DNV"
                }
            ]
        else:
            sample_data = [
                {
                    "항-목 타이틀": "SPECIFICATION DETAILS",
                    "진행 호선 (기준)": "Standard hydraulic mooring winches and windlass units are configured on forecastle deck.",
                    "유사/실적 호선 #1": "Standard <mark style='background-color: #ffff00; color: #ff0000; font-weight: bold;'>electric-driven</mark> mooring winches and windlass units are configured.",
                    "유사/실적 호선 #2": "Standard hydraulic mooring winches and windlass units are configured on forecastle deck."
                }
            ]

        df_sample = pd.DataFrame(sample_data)

        # 조선소 현업 스타일의 커스텀 CSS 적용
        custom_css = """
        <style>
            .shipyard-ui-table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 14px; }
            .shipyard-ui-table th { background-color: #2b4c7e; color: white; padding: 12px; font-weight: bold; border: 1px solid #dee2e6; text-align: center; }
            .shipyard-ui-table td { padding: 12px; border: 1px solid #dee2e6; vertical-align: top; white-space: pre-line; }
            .shipyard-ui-table tr:nth-child(even) { background-color: #f8f9fa; }
        </style>
        """

        # HTML 테이블 렌더링 출력
        html_table = df_sample.to_html(index=False, escape=False, classes="shipyard-ui-table")
        st.markdown(custom_css + html_table, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # 엑셀 다운로드 가상 버튼 구성
        excel_buffer = io.BytesIO()
        with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
            df_sample.to_excel(writer, index=False)

        st.download_button(
            label="📥 클린 텍스트 사양서 엑셀 다운로드 (.xlsx)",
            data=excel_buffer.getvalue(),
            file_name="Yard_Spec_UI_Sample.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )
else:
    # 버튼을 누르기 전 대기 상태일 때 보여줄 안내 가이드
    st.info("💡 상단의 사양서 PDF 파일들을 업로드한 후, **[🚀 사양서 비교 시작]** 버튼을 클릭하면 이 자리에 대조 분석 결과가 출력됩니다.")