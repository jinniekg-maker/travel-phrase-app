
import streamlit as st
from gtts import gTTS
import os
import base64

# --- 데이터 정의 ---
phrases = {
    "일본어": {
        "식당": [
            {"original": "すみません、注文お願いします。", "romaji": "Sumimasen, chūmon onegai shimasu.", "korean": "저기요, 주문 부탁드립니다.", "audio_path": "ja_restaurant_1.mp3"},
            {"original": "これは何ですか？", "romaji": "Kore wa nan desu ka?", "korean": "이것은 무엇입니까?", "audio_path": "ja_restaurant_2.mp3"},
            {"original": "お会計お願いします。", "romaji": "Okaikei onegai shimasu.", "korean": "계산 부탁드립니다.", "audio_path": "ja_restaurant_3.mp3"},
            {"original": "おすすめは何ですか？", "romaji": "Osusume wa nan desu ka?", "korean": "추천 메뉴는 무엇입니까?", "audio_path": "ja_restaurant_4.mp3"},
            {"original": "辛いですか？", "romaji": "Karai desu ka?", "korean": "맵습니까?", "audio_path": "ja_restaurant_5.mp3"},
            {"original": "持ち帰りできますか？", "romaji": "Mochikaeri dekimasu ka?", "korean": "포장되나요?", "audio_path": "ja_restaurant_6.mp3"},
            {"original": "アレルギーがあります。", "romaji": "Arerugī ga arimasu.", "korean": "알레르기가 있습니다.", "audio_path": "ja_restaurant_7.mp3"},
            {"original": "水をお願いします。", "romaji": "Mizu o onegai shimasu.", "korean": "물 부탁드립니다.", "audio_path": "ja_restaurant_8.mp3"},
            {"original": "おいしいです！", "romaji": "Oishii desu!", "korean": "맛있습니다!", "audio_path": "ja_restaurant_9.mp3"},
            {"original": "ごちそうさまでした。", "romaji": "Gochisōsama deshita.", "korean": "잘 먹었습니다.", "audio_path": "ja_restaurant_10.mp3"}
        ],
        "교통": [
            {"original": "〜までお願いします。", "romaji": "〜 made onegai shimasu.", "korean": "〜까지 부탁드립니다.", "audio_path": "ja_transport_1.mp3"},
            {"original": "この電車は〜に行きますか？", "romaji": "Kono densha wa 〜 ni ikimasu ka?", "korean": "이 전철은 〜에 갑니까?", "audio_path": "ja_transport_2.mp3"},
            {"original": "一番近い駅はどこですか？", "romaji": "Ichiban chikai eki wa doko desu ka?", "korean": "가장 가까운 역은 어디입니까?", "audio_path": "ja_transport_3.mp3"},
            {"original": "タクシーを呼んでください。", "romaji": "Takushī o yonde kudasai.", "korean": "택시를 불러주세요.", "audio_path": "ja_transport_4.mp3"},
            {"original": "片道切符をください。", "romaji": "Katamichi kippu o kudasai.", "korean": "편도 티켓 주세요.", "audio_path": "ja_transport_5.mp3"},
            {"original": "往復切符をください。", "romaji": "Ōfuku kippu o kudasai.", "korean": "왕복 티켓 주세요.", "audio_path": "ja_transport_6.mp3"},
            {"original": "次のバスは何時ですか？", "romaji": "Tsugi no basu wa nanji desu ka?", "korean": "다음 버스는 몇 시입니까?", "audio_path": "ja_transport_7.mp3"},
            {"original": "ここで降ろしてください。", "romaji": "Koko de oroshite kudasai.", "korean": "여기서 내려주세요.", "audio_path": "ja_transport_8.mp3"},
            {"original": "道に迷いました。", "romaji": "Michi ni mayoimashita.", "korean": "길을 잃었습니다.", "audio_path": "ja_transport_9.mp3"},
            {"original": "地図を見せてください。", "romaji": "Chizu o misete kudasai.", "korean": "지도를 보여주세요.", "audio_path": "ja_transport_10.mp3"}
        ],
        "쇼핑": [
            {"original": "これを見せてください。", "romaji": "Kore o misete kudasai.", "korean": "이것을 보여주세요.", "audio_path": "ja_shopping_1.mp3"},
            {"original": "試着してもいいですか？", "romaji": "Shichaku shite mo ii desu ka?", "korean": "입어봐도 될까요?", "audio_path": "ja_shopping_2.mp3"},
            {"original": "これはいくらですか？", "romaji": "Kore wa ikura desu ka?", "korean": "이것은 얼마입니까?", "audio_path": "ja_shopping_3.mp3"},
            {"original": "もっと小さいサイズはありますか？", "romaji": "Motto chiisai saizu wa arimasu ka?", "korean": "더 작은 사이즈가 있습니까?", "audio_path": "ja_shopping_4.mp3"},
            {"original": "もっと大きいサイズはありますか？", "romaji": "Motto ōkii saizu wa arimasu ka?", "korean": "더 큰 사이즈가 있습니까?", "audio_path": "ja_shopping_5.mp3"},
            {"original": "色違いはありますか？", "romaji": "Irochigai wa arimasu ka?", "korean": "다른 색깔이 있습니까?", "audio_path": "ja_shopping_6.mp3"},
            {"original": "これをください。", "romaji": "Kore o kudasai.", "korean": "이것으로 주세요.", "audio_path": "ja_shopping_7.mp3"},
            {"original": "免税できますか？", "romaji": "Menzei dekimasu ka?", "korean": "면세 되나요?", "audio_path": "ja_shopping_8.mp3"},
            {"original": "カードで払えますか？", "romaji": "Kādo de haraemasu ka?", "korean": "카드로 결제할 수 있습니까?", "audio_path": "ja_shopping_9.mp3"},
            {"original": "袋は要りません。", "romaji": "Fukuro wa irimasen.", "korean": "봉투는 필요 없습니다.", "audio_path": "ja_shopping_10.mp3"}
        ],
        "긴급상황": [
            {"original": "助けてください！", "romaji": "Tasukete kudasai!", "korean": "도와주세요!", "audio_path": "ja_emergency_1.mp3"},
            {"original": "病院はどこですか？", "romaji": "Byōin wa doko desu ka?", "korean": "병원은 어디입니까?", "audio_path": "ja_emergency_2.mp3"},
            {"original": "警察を呼んでください。", "romaji": "Keisatsu o yonde kudasai.", "korean": "경찰을 불러주세요.", "audio_path": "ja_emergency_3.mp3"},
            {"original": "救急車を呼んでください。", "romaji": "Kyūkyūsha o yonde kudasai.", "korean": "구급차를 불러주세요.", "audio_path": "ja_emergency_4.mp3"},
            {"original": "財布をなくしました。", "romaji": "Saifu o nakushimashita.", "korean": "지갑을 잃어버렸습니다.", "audio_path": "ja_emergency_5.mp3"},
            {"original": "パスポートをなくしました。", "romaji": "Pasupōto o nakushimashita.", "korean": "여권을 잃어버렸습니다.", "audio_path": "ja_emergency_6.mp3"},
            {"original": "気分が悪いです。", "romaji": "Kibun ga warui desu.", "korean": "몸이 좋지 않습니다.", "audio_path": "ja_emergency_7.mp3"},
            {"original": "大使館はどこですか？", "romaji": "Taishikan wa doko desu ka?", "korean": "대사관은 어디입니까?", "audio_path": "ja_emergency_8.mp3"},
            {"original": "電話を貸してください。", "romaji": "Denwa o kashite kudasai.", "korean": "전화를 빌려주세요.", "audio_path": "ja_emergency_9.mp3"},
            {"original": "日本語が話せません。", "romaji": "Nihongo ga hanasemasen.", "korean": "일본어를 할 수 없습니다.", "audio_path": "ja_emergency_10.mp3"}
        ]
    },
    "영어": {
        "식당": [
            {"original": "I'd like to order, please.", "korean": "주문하겠습니다.", "audio_path": "en_restaurant_1.mp3"},
            {"original": "What is this?", "korean": "이것은 무엇입니까?", "audio_path": "en_restaurant_2.mp3"},
            {"original": "Check, please.", "korean": "계산서 부탁드립니다.", "audio_path": "en_restaurant_3.mp3"},
            {"original": "What do you recommend?", "korean": "무엇을 추천하시나요?", "audio_path": "en_restaurant_4.mp3"},
            {"original": "Is it spicy?", "korean": "이것은 맵습니까?", "audio_path": "en_restaurant_5.mp3"},
            {"original": "Can I get this to go?", "korean": "이것을 포장할 수 있나요?", "audio_path": "en_restaurant_6.mp3"},
            {"original": "I have an allergy.", "korean": "저는 알레르기가 있습니다.", "audio_path": "en_restaurant_7.mp3"},
            {"original": "Water, please.", "korean": "물 주세요.", "audio_path": "en_restaurant_8.mp3"},
            {"original": "It's delicious!", "korean": "맛있습니다!", "audio_path": "en_restaurant_9.mp3"},
            {"original": "Thank you for the meal.", "korean": "잘 먹었습니다.", "audio_path": "en_restaurant_10.mp3"}
        ],
        "교통": [
            {"original": "To ~, please.", "korean": "~까지 부탁드립니다.", "audio_path": "en_transport_1.mp3"},
            {"original": "Does this train go to ~?", "korean": "이 기차는 ~에 갑니까?", "audio_path": "en_transport_2.mp3"},
            {"original": "Where is the nearest station?", "korean": "가장 가까운 역은 어디입니까?", "audio_path": "en_transport_3.mp3"},
            {"original": "Please call a taxi.", "korean": "택시를 불러주세요.", "audio_path": "en_transport_4.mp3"},
            {"original": "A one-way ticket, please.", "korean": "편도 티켓 주세요.", "audio_path": "en_transport_5.mp3"},
            {"original": "A round-trip ticket, please.", "korean": "왕복 티켓 주세요.", "audio_path": "en_transport_6.mp3"},
            {"original": "What time is the next bus?", "korean": "다음 버스는 몇 시입니까?", "audio_path": "en_transport_7.mp3"},
            {"original": "Please let me off here.", "korean": "여기서 내려주세요.", "audio_path": "en_transport_8.mp3"},
            {"original": "I'm lost.", "korean": "길을 잃었습니다.", "audio_path": "en_transport_9.mp3"},
            {"original": "Can you show me the map?", "korean": "지도를 보여주세요.", "audio_path": "en_transport_10.mp3"}
        ],
        "쇼핑": [
            {"original": "Can I see this, please?", "korean": "이것을 보여주세요.", "audio_path": "en_shopping_1.mp3"},
            {"original": "Can I try this on?", "korean": "이것을 입어봐도 될까요?", "audio_path": "en_shopping_2.mp3"},
            {"original": "How much is this?", "korean": "이것은 얼마입니까?", "audio_path": "en_shopping_3.mp3"},
            {"original": "Do you have a smaller size?", "korean": "더 작은 사이즈가 있습니까?", "audio_path": "en_shopping_4.mp3"},
            {"original": "Do you have a larger size?", "korean": "더 큰 사이즈가 있습니까?", "audio_path": "en_shopping_5.mp3"},
            {"original": "Do you have this in a different color?", "korean": "다른 색깔이 있습니까?", "audio_path": "en_shopping_6.mp3"},
            {"original": "I'll take this.", "korean": "이것으로 주세요.", "audio_path": "en_shopping_7.mp3"},
            {"original": "Can I get a tax refund?", "korean": "면세 되나요?", "audio_path": "en_shopping_8.mp3"},
            {"original": "Can I pay by card?", "korean": "카드로 결제할 수 있습니까?", "audio_path": "en_shopping_9.mp3"},
            {"original": "No bag, please.", "korean": "봉투는 필요 없습니다.", "audio_path": "en_shopping_10.mp3"}
        ],
        "긴급상황": [
            {"original": "Help!", "korean": "도와주세요!", "audio_path": "en_emergency_1.mp3"},
            {"original": "Where is the hospital?", "korean": "병원은 어디입니까?", "audio_path": "en_emergency_2.mp3"},
            {"original": "Please call the police.", "korean": "경찰을 불러주세요.", "audio_path": "en_emergency_3.mp3"},
            {"original": "Please call an ambulance.", "korean": "구급차를 불러주세요.", "audio_path": "en_emergency_4.mp3"},
            {"original": "I lost my wallet.", "korean": "지갑을 잃어버렸습니다.", "audio_path": "en_emergency_5.mp3"},
            {"original": "I lost my passport.", "korean": "여권을 잃어버렸습니다.", "audio_path": "en_emergency_6.mp3"},
            {"original": "I don't feel well.", "korean": "몸이 좋지 않습니다.", "audio_path": "en_emergency_7.mp3"},
            {"original": "Where is the embassy?", "korean": "대사관은 어디입니까?", "audio_path": "en_emergency_8.mp3"},
            {"original": "Can I use your phone?", "korean": "전화를 빌려주세요.", "audio_path": "en_emergency_9.mp3"},
            {"original": "I don't speak Japanese.", "korean": "일본어를 할 수 없습니다.", "audio_path": "en_emergency_10.mp3"}
        ]
    }
}

# --- 오디오 파일 생성 함수 ---
def generate_audio(text, lang, filename):
    if not os.path.exists("audio_files"): # 오디오 파일을 저장할 디렉토리 생성
        os.makedirs("audio_files")
    filepath = os.path.join("audio_files", filename)
    if not os.path.exists(filepath):
        tts = gTTS(text=text, lang=lang)
        tts.save(filepath)
    return filepath

# --- 오디오 플레이어 함수 ---
def autoplay_audio(file_path: str):
    with open(file_path, "rb") as f:
        data = f.read()
        b64 = base64.b64encode(data).decode()
        md = f"""<audio autoplay="true" src="data:audio/mp3;base64,{b64}"></audio>"""
        st.markdown(md, unsafe_allow_html=True)

# --- Streamlit 앱 레이아웃 ---
st.set_page_config(layout="centered", page_title="여행 필수 문장 학습 앱", page_icon="✈️")

st.title("✈️ 여행 필수 문장 학습 앱")
st.markdown("모바일에서도 편리하게 사용할 수 있는 여행 필수 문장 학습 앱입니다.")

# 언어 선택
selected_language = st.sidebar.radio("언어를 선택하세요:", list(phrases.keys()))

# 상황 선택
selected_category = st.sidebar.radio("상황을 선택하세요:", list(phrases[selected_language].keys()))

st.header(f"{selected_language} - {selected_category} 문장")

# 문장 표시 및 오디오 재생
for i, phrase_data in enumerate(phrases[selected_language][selected_category]):
    col1, col2 = st.columns([4, 1])
    with col1:
        st.markdown(f"### {phrase_data['original']}")
        if selected_language == "일본어":
            st.markdown(f"<p style='color:gray;'><i>{phrase_data['romaji']}</i></p>", unsafe_allow_html=True)
        st.markdown(f"<p style='font-size:1.1em;'>{phrase_data['korean']}</p>", unsafe_allow_html=True)
    with col2:
        if st.button("듣기", key=f"{selected_language}_{selected_category}_{i}"):
            lang_code = "ja" if selected_language == "일본어" else "en"
            audio_filepath = generate_audio(phrase_data['original'], lang_code, phrase_data['audio_path'])
            autoplay_audio(audio_filepath)
    st.markdown("--- ")

# --- CSS for mobile responsiveness and aesthetics ---
st.markdown("""
<style>
    .reportview-container .main .block-container{
        padding-top: 2rem;
        padding-right: 1rem;
        padding-left: 1rem;
        padding-bottom: 2rem;
    }
    .sidebar .sidebar-content {
        padding-top: 2rem;
    }
    h1 {
        color: #2E86C1;
        text-align: center;
    }
    h3 {
        color: #2C3E50;
    }
    p {
        font-family: 'Noto Sans KR', sans-serif;
    }
    .stButton>button {
        background-color: #A9CCE3;
        color: white;
        border-radius: 5px;
        border: none;
        padding: 8px 15px;
        font-size: 16px;
        cursor: pointer;
    }
    .stButton>button:hover {
        background-color: #7FB3D5;
    }
    .stRadio > label > div {
        font-size: 1.1em;
    }
</style>
""", unsafe_allow_html=True)

# Google Fonts for Korean
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700&display=swap" rel="stylesheet">
""", unsafe_allow_html=True)

