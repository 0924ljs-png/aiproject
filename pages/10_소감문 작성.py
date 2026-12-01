
import streamlit as st
from google import genai
import re

# ==========================================
# 1. 기본 페이지 설정
# ==========================================

st.set_page_config(
    page_title="AI 소감문 작성 도우미",
    page_icon="📝",
    layout="wide"
)

# ==========================================
# 2. 파스텔톤 디자인
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #FFF9F5;
}
.main-title {
    text-align: center;
    color: #8C789F;
    font-size: 36px;
    font-weight: bold;
}
.sub-title {
    text-align: center;
    color: #A895B8;
    font-size: 17px;
}
div.stButton > button {
    background-color: #C9B8E4;
    color: white;
    border-radius: 12px;
    border: none;
    height: 48px;
    font-weight: bold;
}
div.stButton > button:hover {
    background-color: #AA96CC;
    color: white;
}
div[data-testid="stFormSubmitButton"] button {
    background-color: #C9B8E4;
    color: white;
    border-radius: 12px;
    height: 48px;
    font-weight: bold;
}
div[data-testid="stFormSubmitButton"] button:hover {
    background-color: #AA96CC;
    color: white;
}
h2, h3 {
    color: #8C789F;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. 제목
# ==========================================

st.markdown(
    '<p class="main-title">📝 AI 소감문 작성 도우미</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">나의 경험과 생각을 멋진 소감문으로 만들어 보자!</p>',
    unsafe_allow_html=True
)

st.divider()

st.info(
    "💡 교육이나 활동에 참여한 경험을 입력하면 "
    "Gemini AI가 나만의 소감문을 작성해 줘!"
)

# ==========================================
# 4. 소감문 작성 단어 30개
# ==========================================

WORDS = {
    "통찰": "사물이나 현상을 꿰뚫어 보는 깊은 이해",
    "체득": "몸소 경험하여 깨닫고 익힘",
    "각성": "깨달아 정신을 차림",
    "자각": "스스로 깨달아 앎",
    "영감": "창조적인 생각이나 자극을 받음",
    "시야": "생각이나 사고가 미치는 범위",
    "성찰": "자신의 마음을 반성하고 살핌",
    "터득": "깊이 생각하여 이치를 깨달음",

    "도약": "더 높은 단계로 발전함",
    "한계": "능력을 넘어서는 선",
    "밑거름": "어떤 일을 이루는 데 기초가 되는 것",
    "자양분": "성장이나 발전에 도움이 되는 요소",
    "원동력": "어떤 일을 추진하게 하는 힘",
    "변곡점": "흐름이나 방향이 크게 바뀌는 지점",
    "발판": "앞으로 나아가기 위한 기초",
    "성숙": "몸과 마음이 자라 깊어짐",

    "열정": "어떤 일에 열중하는 마음",
    "끈기": "쉽게 단념하지 않고 꾸준히 견디는 기운",
    "헌신": "몸과 마음을 바쳐 있는 힘을 다함",
    "연대": "여럿이 함께 일하거나 책임을 짐",
    "소통": "뜻이 서로 통하여 오해가 없음",
    "시너지": "여럿이 힘을 합쳐 더 큰 효과를 냄",
    "책임감": "맡은 임무나 의무를 중요하게 여기는 마음",

    "벅차다": "감격이나 기쁨이 마음속에 가득 참",
    "감사": "고마움을 느끼는 마음",
    "보람": "일을 한 뒤에 얻는 만족감",
    "여운": "일이 끝난 뒤에도 남아 있는 느낌",
    "포부": "앞날에 대한 계획이나 희망",
    "정진": "마음을 가다듬어 힘써 나아감",
    "실천": "생각한 바를 실제로 행함"
}

# ==========================================
# 5. 단어 목록 안내
# ==========================================

with st.expander("📚 소감문 작성에 활용할 단어 30개 살펴보기"):

    categories = {
        "🌱 통찰과 깨달음": [
            "통찰", "체득", "각성", "자각",
            "영감", "시야", "성찰", "터득"
        ],
        "🚀 성장과 변화": [
            "도약", "한계", "밑거름", "자양분",
            "원동력", "변곡점", "발판", "성숙"
        ],
        "🤝 태도와 협력": [
            "열정", "끈기", "헌신", "연대",
            "소통", "시너지", "책임감"
        ],
        "💗 감동과 다짐": [
            "벅차다", "감사", "보람", "여운",
            "포부", "정진", "실천"
        ]
    }

    for category, words in categories.items():
        st.markdown(f"### {category}")

        for word in words:
            st.write(f"• **{word}** : {WORDS[word]}")

# ==========================================
# 6. 사용자 입력 화면
# ==========================================

st.subheader("✏️ 나의 소감문 만들기")

with st.form("reflection_form"):

    # 교육 주제
    topic = st.text_input(
        "1. 어떤 교육이나 활동에 대한 소감문인가요?",
        placeholder="예: 인공지능 활용 교육, 진로 체험, 봉사활동 등"
    )

    # 글자 수
    char_count = st.number_input(
        "2. 원하는 소감문 글자 수 (공백 포함)",
        min_value=100,
        max_value=2000,
        value=500,
        step=50
    )

    st.caption(
        "완성형과 문단별 소감문 각각에 적용되는 목표 글자 수야. "
        "AI가 최대한 가깝게 작성해 줘."
    )

    st.divider()

    # 단어 선택
    st.markdown("### 3. 소감문에 포함할 단어 선택")

    st.write(
        "아래 30개 단어 중에서 최소 5개, 최대 20개를 선택해 줘."
    )

    selected_words = st.multiselect(
        "활용할 단어",
        options=list(WORDS.keys()),
        format_func=lambda word: f"{word} : {WORDS[word]}",
        placeholder="단어를 선택해 줘!",
        key="selected_words"
    )

    st.caption(
        f"현재 선택한 단어: {len(selected_words)}개 / 5~20개"
    )

    st.divider()

    # 간단한 소감
    st.markdown("### 4. 나의 간단한 소감 (선택 사항)")

    personal_opinion = st.text_area(
        "교육이나 활동을 통해 느낀 점을 자유롭게 작성해 줘.",
        placeholder=(
            "예: 평소에 몰랐던 내용을 배울 수 있어서 좋았다. "
            "친구들과 함께 활동하면서 협력의 중요성을 느꼈다."
        ),
        height=130
    )

    st.divider()

    # 문체 선택
    st.markdown("### 5. 소감문 문체 선택")

    writing_style = st.radio(
        "어떤 말투로 작성할까?",
        [
            "학생다운 자연스럽고 진솔한 말투",
            "학교생활기록부에 어울리는 격식 있고 전문적인 말투"
        ],
        index=0
    )

    submitted = st.form_submit_button(
        "✨ 소감문 생성하기 / 다시 생성하기",
        use_container_width=True
    )

# ==========================================
# 7. AI 소감문 생성 함수
# ==========================================

def create_reflection(
    topic,
    char_count,
    selected_words,
    personal_opinion,
    writing_style
):

    # Streamlit Secrets에서 API 키 가져오기
    try:
        api_key = st.secrets["gmini_api"]
    except Exception:
        raise ValueError(
            "Gemini API 키를 찾을 수 없어. "
            "Streamlit Secrets에 gmini_api가 등록되어 있는지 확인해 줘."
        )

    if not api_key:
        raise ValueError("Gemini API 키가 비어 있어.")

    # Gemini 클라이언트 생성
    client = genai.Client(api_key=api_key)

    word_text = ", ".join(selected_words)

    if personal_opinion.strip():
        opinion_text = personal_opinion
    else:
        opinion_text = (
            "사용자가 별도의 소감을 입력하지 않았어. "
            "교육 주제만 활용하고 구체적인 경험을 지어내지 마."
        )

    prompt = f"""
너는 학생들의 교육 활동 소감문 작성을 도와주는 전문적인 글쓰기 도우미야.

다음 정보를 바탕으로 소감문을 작성해 줘.

[입력 정보]

교육 및 활동 주제:
{topic}

목표 글자 수:
각 소감문 약 {char_count}자 (공백 포함)

선택한 필수 단어:
{word_text}

학생이 직접 작성한 간단한 소감:
{opinion_text}

작성 문체:
{writing_style}

[작성 규칙]

1. 반드시 한국어로 작성해.
2. 선택한 단어를 두 소감문에 모두 빠짐없이 포함해.
3. 선택한 단어를 억지로 나열하지 말고 문맥에 맞게 자연스럽게 사용해.
4. 목표 글자 수에 최대한 가깝게 작성해.
5. 공백 포함 글자 수를 기준으로 작성해.
6. 학생의 경험과 생각을 중심으로 진솔하게 작성해.
7. 사용자가 알려주지 않은 구체적인 경험이나 사실은 지어내지 마.
8. 지나치게 과장하거나 어려운 표현을 남용하지 마.
9. 학생이 읽고 자신의 경험에 맞게 수정할 수 있도록 자연스럽게 작성해.
10. 두 소감문은 같은 내용을 복사하지 말고 형식에 맞게 각각 작성해.

[출력 형식]

반드시 아래 표시를 그대로 사용해.

[완성형 소감문]

하나의 자연스럽게 연결된 완성형 소감문을 작성해.

[문단별 소감문]

다음 네 가지 문단으로 구분해 작성해.

1. 도입: 교육이나 활동에 참여하게 된 계기와 기대
2. 활동 내용: 무엇을 배우고 경험했는지
3. 느낀 점: 새롭게 알게 된 점과 성장 및 변화
4. 앞으로의 다짐: 배운 점을 앞으로 어떻게 활용할 것인지

각 문단은 자연스럽게 연결되도록 작성해.

다른 설명이나 인사말은 출력하지 마.
"""

    # Gemini API 호출
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    if not response.text:
        raise ValueError(
            "AI가 결과를 반환하지 않았어. 다시 시도해 줘."
        )

    return response.text.strip()


# ==========================================
# 8. AI 응답 결과 분리
# ==========================================

def split_result(result):

    full_marker = "[완성형 소감문]"
    paragraph_marker = "[문단별 소감문]"

    if full_marker in result and paragraph_marker in result:

        content = result.split(full_marker, 1)[1]

        full_text, paragraph_text = content.split(
            paragraph_marker, 1
        )

        return full_text.strip(), paragraph_text.strip()

    return result.strip(), (
        "AI 응답을 문단별로 구분하지 못했어. "
        "다시 생성해 보면 더 정확하게 구분할 수 있어."
    )


# ==========================================
# 9. 소감문 생성 실행
# ==========================================

if submitted:

    # 입력값 검증
    if not topic.strip():
        st.error("⚠️ 교육이나 활동 주제를 입력해 줘.")

    elif len(selected_words) < 5:
        st.error("⚠️ 단어를 최소 5개 선택해야 해!")

    elif len(selected_words) > 20:
        st.error("⚠️ 단어는 최대 20개까지 선택할 수 있어!")

    else:

        with st.spinner(
            "🤖 Gemini AI가 멋진 소감문을 작성하고 있어..."
        ):

            try:
                result = create_reflection(
                    topic=topic,
                    char_count=char_count,
                    selected_words=selected_words,
                    personal_opinion=personal_opinion,
                    writing_style=writing_style
                )

                full_text, paragraph_text = split_result(result)

                st.session_state["full_text"] = full_text
                st.session_state["paragraph_text"] = paragraph_text
                st.session_state["selected_words_result"] = selected_words
                st.session_state["target_chars"] = char_count

                st.success("🎉 소감문 작성이 완료되었어!")

            except Exception as e:
                st.error("소감문 생성 중 문제가 발생했어.")
                st.caption(f"오류 내용: {str(e)}")


# ==========================================
# 10. 작성 결과 출력
# ==========================================

if "full_text" in st.session_state:

    st.divider()

    st.markdown(
        "<h2 style='text-align:center;'>🌷 AI 소감문 작성 결과</h2>",
        unsafe_allow_html=True
    )

    st.write(
        "마음에 드는 결과를 확인하고 복사해서 활용해 봐!"
    )

    full_text = st.session_state["full_text"]
    paragraph_text = st.session_state["paragraph_text"]
    selected_words_result = st.session_state["selected_words_result"]
    target_chars = st.session_state["target_chars"]

    # 완성형 소감문
    with st.container(border=True):

        st.subheader("📝 ① 완성형 소감문")

        st.caption(
            f"현재 글자 수: {len(full_text)}자 / "
            f"목표: {target_chars}자 (공백 포함)"
        )

        st.code(
            full_text,
            language=None
        )

        st.download_button(
            "📥 완성형 소감문 다운로드",
            data=full_text,
            file_name="완성형_소감문.txt",
            mime="text/plain",
            use_container_width=True
        )

        missing_full = [
            word for word in selected_words_result
            if word not in full_text
        ]

        if missing_full:
            st.warning(
                "다음 선택 단어가 완성형 소감문에 포함되지 않았어: "
                + ", ".join(missing_full)
            )
        else:
            st.success("선택한 단어 100% 포함 확인!")

    # 문단별 소감문
    with st.container(border=True):

        st.subheader("📖 ② 문단별 소감문")

        st.caption(
            f"현재 글자 수: {len(paragraph_text)}자 / "
            f"목표: {target_chars}자 (공백 포함)"
        )

        st.code(
            paragraph_text,
            language=None
        )

        st.download_button(
            "📥 문단별 소감문 다운로드",
            data=paragraph_text,
            file_name="문단별_소감문.txt",
            mime="text/plain",
            use_container_width=True
        )

        missing_paragraph = [
            word for word in selected_words_result
            if word not in paragraph_text
        ]

        if missing_paragraph:
            st.warning(
                "다음 선택 단어가 문단별 소감문에 포함되지 않았어: "
                + ", ".join(missing_paragraph)
            )
        else:
            st.success("선택한 단어 100% 포함 확인!")

    st.divider()

    st.markdown("### 💡 소감문 작성 팁")

    st.info(
        "AI가 작성한 소감문을 그대로 제출하기보다는 "
        "자신의 실제 경험과 생각에 맞게 읽어 보고 수정하면 "
        "더 좋은 소감문을 완성할 수 있어!"
    )

# ==========================================
# 11. 하단 안내
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#A895B8;">
        🌸 AI Reflection Writer 🌸<br>
        나의 경험을 기록하고, 나의 성장을 표현하자!
    </div>
    """,
    unsafe_allow_html=True
)
