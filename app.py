
import streamlit as st
from gtts import gTTS
import os
import base64
from datetime import date

# --- 데이터 정의 ---
# 각 날짜(또는 학습 단계)별로 문장과 단어를 정의합니다.
# 실제 앱에서는 이 데이터를 데이터베이스나 외부 파일에서 로드할 수 있습니다.
lessons = {
    "day_1": {
        "phrases": {
            "일본어": {
                "식당": [
                    {"original": "すみません、注文お願いします。", "romaji": "Sumimasen, chūmon onegai shimasu.", "korean": "저기요, 주문 부탁드립니다.", "audio_path": "ja_restaurant_1_d1.mp3"},
                    {"original": "これは何ですか？", "romaji": "Kore wa nan desu ka?", "korean": "이것은 무엇입니까?", "audio_path": "ja_restaurant_2_d1.mp3"},
                    {"original": "お会計お願いします。", "romaji": "Okaikei onegai shimasu.", "korean": "계산 부탁드립니다.", "audio_path": "ja_restaurant_3_d1.mp3"},
                    {"original": "おすすめは何ですか？", "romaji": "Osusume wa nan desu ka?", "korean": "추천 메뉴는 무엇입니까?", "audio_path": "ja_restaurant_4_d1.mp3"},
                    {"original": "辛いですか？", "romaji": "Karai desu ka?", "korean": "맵습니까?", "audio_path": "ja_restaurant_5_d1.mp3"},
                    {"original": "持ち帰りできますか？", "romaji": "Mochikaeri dekimasu ka?", "korean": "포장되나요?", "audio_path": "ja_restaurant_6_d1.mp3"},
                    {"original": "アレルギーがあります。", "romaji": "Arerugī ga arimasu.", "korean": "알레르기가 있습니다.", "audio_path": "ja_restaurant_7_d1.mp3"},
                    {"original": "水をお願いします。", "romaji": "Mizu o onegai shimasu.", "korean": "물 부탁드립니다.", "audio_path": "ja_restaurant_8_d1.mp3"},
                    {"original": "おいしいです！", "romaji": "Oishii desu!", "korean": "맛있습니다!", "audio_path": "ja_restaurant_9_d1.mp3"},
                    {"original": "ごちそうさまでした。", "romaji": "Gochisōsama deshita.", "korean": "잘 먹었습니다.", "audio_path": "ja_restaurant_10_d1.mp3"},
                    {"original": "予約をお願いします。", "romaji": "Yoyaku o onegai shimasu.", "korean": "예약 부탁드립니다.", "audio_path": "ja_restaurant_11_d1.mp3"}
                ],
                "교통": [
                    {"original": "〜までお願いします。", "romaji": "〜 made onegai shimasu.", "korean": "〜까지 부탁드립니다.", "audio_path": "ja_transport_1_d1.mp3"},
                    {"original": "この電車は〜に行きますか？", "romaji": "Kono densha wa 〜 ni ikimasu ka?", "korean": "이 전철은 〜에 갑니까?", "audio_path": "ja_transport_2_d1.mp3"},
                    {"original": "一番近い駅はどこですか？", "romaji": "Ichiban chikai eki wa doko desu ka?", "korean": "가장 가까운 역은 어디입니까?", "audio_path": "ja_transport_3_d1.mp3"},
                    {"original": "タクシーを呼んでください。", "romaji": "Takushī o yonde kudasai.", "korean": "택시를 불러주세요.", "audio_path": "ja_transport_4_d1.mp3"},
                    {"original": "片道切符をください。", "romaji": "Katamichi kippu o kudasai.", "korean": "편도 티켓 주세요.", "audio_path": "ja_transport_5_d1.mp3"},
                    {"original": "往復切符をください。", "romaji": "Ōfuku kippu o kudasai.", "korean": "왕복 티켓 주세요.", "audio_path": "ja_transport_6_d1.mp3"},
                    {"original": "次のバスは何時ですか？", "romaji": "Tsugi no basu wa nanji desu ka?", "korean": "다음 버스는 몇 시입니까?", "audio_path": "ja_transport_7_d1.mp3"},
                    {"original": "ここで降ろしてください。", "romaji": "Koko de oroshite kudasai.", "korean": "여기서 내려주세요.", "audio_path": "ja_transport_8_d1.mp3"},
                    {"original": "道に迷いました。", "romaji": "Michi ni mayoimashita.", "korean": "길을 잃었습니다.", "audio_path": "ja_transport_9_d1.mp3"},
                    {"original": "地図を見せてください。", "romaji": "Chizu o misete kudasai.", "korean": "지도를 보여주세요.", "audio_path": "ja_transport_10_d1.mp3"},
                    {"original": "このバスはどこ行きですか？", "romaji": "Kono basu wa doko iki desu ka?", "korean": "이 버스는 어디로 갑니까?", "audio_path": "ja_transport_11_d1.mp3"}
                ],
                "쇼핑": [
                    {"original": "これを見せてください。", "romaji": "Kore o misete kudasai.", "korean": "이것을 보여주세요.", "audio_path": "ja_shopping_1_d1.mp3"},
                    {"original": "試着してもいいですか？", "romaji": "Shichaku shite mo ii desu ka?", "korean": "입어봐도 될까요?", "audio_path": "ja_shopping_2_d1.mp3"},
                    {"original": "これはいくらですか？", "romaji": "Kore wa ikura desu ka?", "korean": "이것은 얼마입니까?", "audio_path": "ja_shopping_3_d1.mp3"},
                    {"original": "もっと小さいサイズはありますか？", "romaji": "Motto chiisai saizu wa arimasu ka?", "korean": "더 작은 사이즈가 있습니까?", "audio_path": "ja_shopping_4_d1.mp3"},
                    {"original": "もっと大きいサイズはありますか？", "romaji": "Motto ōkii saizu wa arimasu ka?", "korean": "더 큰 사이즈가 있습니까?", "audio_path": "ja_shopping_5_d1.mp3"},
                    {"original": "色違いはありますか？", "romaji": "Irochigai wa arimasu ka?", "korean": "다른 색깔이 있습니까?", "audio_path": "ja_shopping_6_d1.mp3"},
                    {"original": "これをください。", "romaji": "Kore o kudasai.", "korean": "이것으로 주세요.", "audio_path": "ja_shopping_7_d1.mp3"},
                    {"original": "免税できますか？", "romaji": "Menzei dekimasu ka?", "korean": "면세 되나요?", "audio_path": "ja_shopping_8_d1.mp3"},
                    {"original": "カードで払えますか？", "romaji": "Kādo de haraemasu ka?", "korean": "카드로 결제할 수 있습니까?", "audio_path": "ja_shopping_9_d1.mp3"},
                    {"original": "袋は要りません。", "romaji": "Fukuro wa irimasen.", "korean": "봉투는 필요 없습니다.", "audio_path": "ja_shopping_10_d1.mp3"},
                    {"original": "プレゼント用に包装してください。", "romaji": "Purezento yō ni hōsō shite kudasai.", "korean": "선물용으로 포장해 주세요.", "audio_path": "ja_shopping_11_d1.mp3"}
                ],
                "긴급상황": [
                    {"original": "助けてください！", "romaji": "Tasukete kudasai!", "korean": "도와주세요!", "audio_path": "ja_emergency_1_d1.mp3"},
                    {"original": "病院はどこですか？", "romaji": "Byōin wa doko desu ka?", "korean": "병원은 어디입니까?", "audio_path": "ja_emergency_2_d1.mp3"},
                    {"original": "警察を呼んでください。", "romaji": "Keisatsu o yonde kudasai.", "korean": "경찰을 불러주세요.", "audio_path": "ja_emergency_3_d1.mp3"},
                    {"original": "救急車を呼んでください。", "romaji": "Kyūkyūsha o yonde kudasai.", "korean": "구급차를 불러주세요.", "audio_path": "ja_emergency_4_d1.mp3"},
                    {"original": "財布をなくしました。", "romaji": "Saifu o nakushimashita.", "korean": "지갑을 잃어버렸습니다.", "audio_path": "ja_emergency_5_d1.mp3"},
                    {"original": "パスポートをなくしました。", "romaji": "Pasupōto o nakushimashita.", "korean": "여권을 잃어버렸습니다.", "audio_path": "ja_emergency_6_d1.mp3"},
                    {"original": "気分が悪いです。", "romaji": "Kibun ga warui desu.", "korean": "몸이 좋지 않습니다.", "audio_path": "ja_emergency_7_d1.mp3"},
                    {"original": "大使館はどこですか？", "romaji": "Taishikan wa doko desu ka?", "korean": "대사관은 어디입니까?", "audio_path": "ja_emergency_8_d1.mp3"},
                    {"original": "電話を貸してください。", "romaji": "Denwa o kashite kudasai.", "korean": "전화를 빌려주세요.", "audio_path": "ja_emergency_9_d1.mp3"},
                    {"original": "日本語が話せません。", "romaji": "Nihongo ga hanasemasen.", "korean": "일본어를 할 수 없습니다.", "audio_path": "ja_emergency_10_d1.mp3"},
                    {"original": "助けが必要です。", "romaji": "Tasuke ga hitsuyō desu.", "korean": "도움이 필요합니다.", "audio_path": "ja_emergency_11_d1.mp3"}
                ]
            },
            "영어": {
                "식당": [
                    {"original": "I\'d like to order, please.", "korean": "주문하겠습니다.", "audio_path": "en_restaurant_1_d1.mp3"},
                    {"original": "What is this?", "korean": "이것은 무엇입니까?", "audio_path": "en_restaurant_2_d1.mp3"},
                    {"original": "Check, please.", "korean": "계산서 부탁드립니다.", "audio_path": "en_restaurant_3_d1.mp3"},
                    {"original": "What do you recommend?", "korean": "무엇을 추천하시나요?", "audio_path": "en_restaurant_4_d1.mp3"},
                    {"original": "Is it spicy?", "korean": "이것은 맵습니까?", "audio_path": "en_restaurant_5_d1.mp3"},
                    {"original": "Can I get this to go?", "korean": "이것을 포장할 수 있나요?", "audio_path": "en_restaurant_6_d1.mp3"},
                    {"original": "I have an allergy.", "korean": "저는 알레르기가 있습니다.", "audio_path": "en_restaurant_7_d1.mp3"},
                    {"original": "Water, please.", "korean": "물 주세요.", "audio_path": "en_restaurant_8_d1.mp3"},
                    {"original": "It\'s delicious!", "korean": "맛있습니다!", "audio_path": "en_restaurant_9_d1.mp3"},
                    {"original": "Thank you for the meal.", "korean": "잘 먹었습니다.", "audio_path": "en_restaurant_10_d1.mp3"},
                    {"original": "Can I make a reservation?", "korean": "예약할 수 있나요?", "audio_path": "en_restaurant_11_d1.mp3"}
                ],
                "교통": [
                    {"original": "To ~, please.", "korean": "~까지 부탁드립니다.", "audio_path": "en_transport_1_d1.mp3"},
                    {"original": "Does this train go to ~?", "korean": "이 기차는 ~에 갑니까?", "audio_path": "en_transport_2_d1.mp3"},
                    {"original": "Where is the nearest station?", "korean": "가장 가까운 역은 어디입니까?", "audio_path": "en_transport_3_d1.mp3"},
                    {"original": "Please call a taxi.", "korean": "택시를 불러주세요.", "audio_path": "en_transport_4_d1.mp3"},
                    {"original": "A one-way ticket, please.", "korean": "편도 티켓 주세요.", "audio_path": "en_transport_5_d1.mp3"},
                    {"original": "A round-trip ticket, please.", "korean": "왕복 티켓 주세요.", "audio_path": "en_transport_6_d1.mp3"},
                    {"original": "What time is the next bus?", "korean": "다음 버스는 몇 시입니까?", "audio_path": "en_transport_7_d1.mp3"},
                    {"original": "Please let me off here.", "korean": "여기서 내려주세요.", "audio_path": "en_transport_8_d1.mp3"},
                    {"original": "I\'m lost.", "korean": "길을 잃었습니다.", "audio_path": "en_transport_9_d1.mp3"},
                    {"original": "Can you show me the map?", "korean": "지도를 보여주세요.", "audio_path": "en_transport_10_d1.mp3"},
                    {"original": "Which way is the exit?", "korean": "출구는 어느 쪽입니까?", "audio_path": "en_transport_11_d1.mp3"}
                ],
                "쇼핑": [
                    {"original": "Can I see this, please?", "korean": "이것을 보여주세요.", "audio_path": "en_shopping_1_d1.mp3"},
                    {"original": "Can I try this on?", "korean": "이것을 입어봐도 될까요?", "audio_path": "en_shopping_2_d1.mp3"},
                    {"original": "How much is this?", "korean": "이것은 얼마입니까?", "audio_path": "en_shopping_3_d1.mp3"},
                    {"original": "Do you have a smaller size?", "korean": "더 작은 사이즈가 있습니까?", "audio_path": "en_shopping_4_d1.mp3"},
                    {"original": "Do you have a larger size?", "korean": "더 큰 사이즈가 있습니까?", "audio_path": "en_shopping_5_d1.mp3"},
                    {"original": "Do you have this in a different color?", "korean": "다른 색깔이 있습니까?", "audio_path": "en_shopping_6_d1.mp3"},
                    {"original": "I\'ll take this.", "korean": "이것으로 주세요.", "audio_path": "en_shopping_7_d1.mp3"},
                    {"original": "Can I get a tax refund?", "korean": "면세 되나요?", "audio_path": "en_shopping_8_d1.mp3"},
                    {"original": "Can I pay by card?", "korean": "카드로 결제할 수 있습니까?", "audio_path": "en_shopping_9_d1.mp3"},
                    {"original": "No bag, please.", "korean": "봉투는 필요 없습니다.", "audio_path": "en_shopping_10_d1.mp3"},
                    {"original": "Can I get a receipt?", "korean": "영수증 주시겠어요?", "audio_path": "en_shopping_11_d1.mp3"}
                ],
                "긴급상황": [
                    {"original": "Help!", "korean": "도와주세요!", "audio_path": "en_emergency_1_d1.mp3"},
                    {"original": "Where is the hospital?", "korean": "병원은 어디입니까?", "audio_path": "en_emergency_2_d1.mp3"},
                    {"original": "Please call the police.", "korean": "경찰을 불러주세요.", "audio_path": "en_emergency_3_d1.mp3"},
                    {"original": "Please call an ambulance.", "korean": "구급차를 불러주세요.", "audio_path": "en_emergency_4_d1.mp3"},
                    {"original": "I lost my wallet.", "korean": "지갑을 잃어버렸습니다.", "audio_path": "en_emergency_5_d1.mp3"},
                    {"original": "I lost my passport.", "korean": "여권을 잃어버렸습니다.", "audio_path": "en_emergency_6_d1.mp3"},
                    {"original": "I don\'t feel well.", "korean": "몸이 좋지 않습니다.", "audio_path": "en_emergency_7_d1.mp3"},
                    {"original": "Where is the embassy?", "korean": "대사관은 어디입니까?", "audio_path": "en_emergency_8_d1.mp3"},
                    {"original": "Can I use your phone?", "korean": "전화를 빌려주세요.", "audio_path": "en_emergency_9_d1.mp3"},
                    {"original": "I don\'t speak Japanese.", "korean": "일본어를 할 수 없습니다.", "audio_path": "en_emergency_10_d1.mp3"},
                    {"original": "I need a doctor.", "korean": "의사가 필요합니다.", "audio_path": "en_emergency_11_d1.mp3"}
                ]
            }
        },
        "words": {
            "일본어": [
                {"word": "こんにちは", "romaji": "Konnichiwa", "meaning": "안녕하세요", "audio_path": "ja_word_1_d1.mp3"},
                {"word": "ありがとう", "romaji": "Arigatō", "meaning": "감사합니다", "audio_path": "ja_word_2_d1.mp3"},
                {"word": "さようなら", "romaji": "Sayōnara", "meaning": "안녕히 계세요/가세요", "audio_path": "ja_word_3_d1.mp3"},
                {"word": "はい", "romaji": "Hai", "meaning": "네", "audio_path": "ja_word_4_d1.mp3"},
                {"word": "いいえ", "romaji": "Iie", "meaning": "아니요", "audio_path": "ja_word_5_d1.mp3"},
                {"word": "ごめんなさい", "romaji": "Gomen nasai", "meaning": "미안합니다", "audio_path": "ja_word_6_d1.mp3"},
                {"word": "お願いします", "romaji": "Onegai shimasu", "meaning": "부탁합니다", "audio_path": "ja_word_7_d1.mp3"},
                {"word": "どうぞ", "romaji": "Dōzo", "meaning": "어서오세요/자", "audio_path": "ja_word_8_d1.mp3"},
                {"word": "おいしい", "romaji": "Oishii", "meaning": "맛있다", "audio_path": "ja_word_9_d1.mp3"},
                {"word": "きれい", "romaji": "Kirei", "meaning": "예쁘다/깨끗하다", "audio_path": "ja_word_10_d1.mp3"},
                {"word": "すみません", "romaji": "Sumimasen", "meaning": "실례합니다/죄송합니다", "audio_path": "ja_word_11_d1.mp3"}
            ],
            "영어": [
                {"word": "Hello", "meaning": "안녕하세요", "audio_path": "en_word_1_d1.mp3"},
                {"word": "Thank you", "meaning": "감사합니다", "audio_path": "en_word_2_d1.mp3"},
                {"word": "Goodbye", "meaning": "안녕히 계세요/가세요", "audio_path": "en_word_3_d1.mp3"},
                {"word": "Yes", "meaning": "네", "audio_path": "en_word_4_d1.mp3"},
                {"word": "No", "meaning": "아니요", "audio_path": "en_word_5_d1.mp3"},
                {"word": "Sorry", "meaning": "미안합니다", "audio_path": "en_word_6_d1.mp3"},
                {"word": "Please", "meaning": "부탁합니다", "audio_path": "en_word_7_d1.mp3"},
                {"word": "Excuse me", "meaning": "실례합니다", "audio_path": "en_word_8_d1.mp3"},
                {"word": "Delicious", "meaning": "맛있는", "audio_path": "en_word_9_d1.mp3"},
                {"word": "Beautiful", "meaning": "아름다운", "audio_path": "en_word_10_d1.mp3"},
                {"word": "Help", "meaning": "도움", "audio_path": "en_word_11_d1.mp3"}
            ]
        }
    },
    "day_2": {
        "phrases": {
            "일본어": {
                "식당": [
                    {"original": "おすすめのメニューはありますか？", "romaji": "Osusume no menyū wa arimasu ka?", "korean": "추천 메뉴가 있습니까?", "audio_path": "ja_restaurant_1_d2.mp3"},
                    {"original": "ベジタリアンメニューはありますか？", "romaji": "Bejitarian menyū wa arimasu ka?", "korean": "채식 메뉴가 있습니까?", "audio_path": "ja_restaurant_2_d2.mp3"},
                    {"original": "予約しています。", "romaji": "Yoyaku shite imasu.", "korean": "예약했습니다.", "audio_path": "ja_restaurant_3_d2.mp3"},
                    {"original": "窓際の席をお願いします。", "romaji": "Madogiwa no seki o onegai shimasu.", "korean": "창가 자리 부탁드립니다.", "audio_path": "ja_restaurant_4_d2.mp3"},
                    {"original": "お水、もう一杯ください。", "romaji": "Omizu, mō ippai kudasai.", "korean": "물 한 잔 더 주세요.", "audio_path": "ja_restaurant_5_d2.mp3"},
                    {"original": "これは辛いですか？", "romaji": "Kore wa karai desu ka?", "korean": "이것은 맵습니까?", "audio_path": "ja_restaurant_6_d2.mp3"},
                    {"original": "デザートは何がありますか？", "romaji": "Dezāto wa nani ga arimasu ka?", "korean": "디저트는 무엇이 있습니까?", "audio_path": "ja_restaurant_7_d2.mp3"},
                    {"original": "持ち帰りでお願いします。", "romaji": "Mochikaeri de onegai shimasu.", "korean": "포장으로 부탁드립니다.", "audio_path": "ja_restaurant_8_d2.mp3"},
                    {"original": "ごちそうさまでした、とても美味しかったです。", "romaji": "Gochisōsama deshita, totemo oishikatta desu.", "korean": "잘 먹었습니다, 정말 맛있었습니다.", "audio_path": "ja_restaurant_9_d2.mp3"},
                    {"original": "領収書をください。", "romaji": "Ryōshūsho o kudasai.", "korean": "영수증 주세요.", "audio_path": "ja_restaurant_10_d2.mp3"},
                    {"original": "アレルギー対応は可能ですか？", "romaji": "Arerugī taiō wa kanō desu ka?", "korean": "알레르기 대응이 가능합니까?", "audio_path": "ja_restaurant_11_d2.mp3"}
                ],
                "교통": [
                    {"original": "このバスはどこへ行きますか？", "romaji": "Kono basu wa doko e ikimasu ka?", "korean": "이 버스는 어디로 갑니까?", "audio_path": "ja_transport_1_d2.mp3"},
                    {"original": "〜行きの電車はどれですか？", "romaji": "〜 iki no densha wa dore desu ka?", "korean": "〜행 전철은 어느 것입니까?", "audio_path": "ja_transport_2_d2.mp3"},
                    {"original": "次の駅はどこですか？", "romaji": "Tsugi no eki wa doko desu ka?", "korean": "다음 역은 어디입니까?", "audio_path": "ja_transport_3_d2.mp3"},
                    {"original": "この切符で乗れますか？", "romaji": "Kono kippu de noremasu ka?", "korean": "이 표로 탈 수 있습니까?", "audio_path": "ja_transport_4_d2.mp3"},
                    {"original": "乗り換えは必要ですか？", "romaji": "Norikae wa hitsuyō desu ka?", "korean": "환승해야 합니까?", "audio_path": "ja_transport_5_d2.mp3"},
                    {"original": "空港までどのくらいかかりますか？", "romaji": "Kūkō made dono kurai kakarimasu ka?", "korean": "공항까지 얼마나 걸립니까?", "audio_path": "ja_transport_6_d2.mp3"},
                    {"original": "この席は空いていますか？", "romaji": "Kono seki wa aite imasu ka?", "korean": "이 자리는 비어있습니까?", "audio_path": "ja_transport_7_d2.mp3"},
                    {"original": "終点までお願いします。", "romaji": "Shūten made onegai shimasu.", "korean": "종점까지 부탁드립니다.", "audio_path": "ja_transport_8_d2.mp3"},
                    {"original": "一番早い便はいつですか？", "romaji": "Ichiban hayai bin wa itsu desu ka?", "korean": "가장 빠른 비행기는 언제입니까?", "audio_path": "ja_transport_9_d2.mp3"},
                    {"original": "レンタカーを借りたいのですが。", "romaji": "Rentakā o karitai no desu ga.", "korean": "렌터카를 빌리고 싶습니다만.", "audio_path": "ja_transport_10_d2.mp3"},
                    {"original": "このバス停はどこですか？", "romaji": "Kono basutei wa doko desu ka?", "korean": "이 버스 정류장은 어디입니까?", "audio_path": "ja_transport_11_d2.mp3"}
                ],
                "쇼핑": [
                    {"original": "これは日本製ですか？", "romaji": "Kore wa Nihonsei desu ka?", "korean": "이것은 일본산입니까?", "audio_path": "ja_shopping_1_d2.mp3"},
                    {"original": "他に何かありますか？", "romaji": "Hoka ni nani ka arimasu ka?", "korean": "다른 것은 없습니까?", "audio_path": "ja_shopping_2_d2.mp3"},
                    {"original": "これの値段は？", "romaji": "Kore no nedan wa?", "korean": "이것의 가격은?", "audio_path": "ja_shopping_3_d2.mp3"},
                    {"original": "試着室はどこですか？", "romaji": "Shichakushitsu wa doko desu ka?", "korean": "탈의실은 어디입니까?", "audio_path": "ja_shopping_4_d2.mp3"},
                    {"original": "セール品ですか？", "romaji": "Sēru-hin desu ka?", "korean": "세일 상품입니까?", "audio_path": "ja_shopping_5_d2.mp3"},
                    {"original": "これは免税対象ですか？", "romaji": "Kore wa menzei taishō desu ka?", "korean": "이것은 면세 대상입니까?", "audio_path": "ja_shopping_6_d2.mp3"},
                    {"original": "クレジットカードは使えますか？", "romaji": "Kurejitto kādo wa tsukaemasu ka?", "korean": "신용카드를 사용할 수 있습니까?", "audio_path": "ja_shopping_7_d2.mp3"},
                    {"original": "包装してください。", "romaji": "Hōsō shite kudasai.", "korean": "포장해 주세요.", "audio_path": "ja_shopping_8_d2.mp3"},
                    {"original": "これはプレゼントです。", "romaji": "Kore wa purezento desu.", "korean": "이것은 선물입니다.", "audio_path": "ja_shopping_9_d2.mp3"},
                    {"original": "ありがとうございました。", "romaji": "Arigatō gozaimashita.", "korean": "감사합니다.", "audio_path": "ja_shopping_10_d2.mp3"},
                    {"original": "返品できますか？", "romaji": "Henpin dekimasu ka?", "korean": "반품할 수 있습니까?", "audio_path": "ja_shopping_11_d2.mp3"}
                ],
                "긴급상황": [
                    {"original": "道に迷いました。", "romaji": "Michi ni mayoimashita.", "korean": "길을 잃었습니다.", "audio_path": "ja_emergency_1_d2.mp3"},
                    {"original": "助けてください。", "romaji": "Tasukete kudasai.", "korean": "도와주세요.", "audio_path": "ja_emergency_2_d2.mp3"},
                    {"original": "落とし物をしました。", "romaji": "Otoshimono o shimashita.", "korean": "분실물을 했습니다.", "audio_path": "ja_emergency_3_d2.mp3"},
                    {"original": "パスポートをなくしました。", "romaji": "Pasupōto o nakushimashita.", "korean": "여권을 잃어버렸습니다.", "audio_path": "ja_emergency_4_d2.mp3"},
                    {"original": "気分が悪いです。", "romaji": "Kibun ga warui desu.", "korean": "몸이 좋지 않습니다.", "audio_path": "ja_emergency_5_d2.mp3"},
                    {"original": "医者を呼んでください。", "romaji": "Isha o yonde kudasai.", "korean": "의사를 불러주세요.", "audio_path": "ja_emergency_6_d2.mp3"},
                    {"original": "大使館の場所はどこですか？", "romaji": "Taishikan no basho wa doko desu ka?", "korean": "대사관 위치는 어디입니까?", "audio_path": "ja_emergency_7_d2.mp3"},
                    {"original": "警察署はどこですか？", "romaji": "Keisatsusho wa doko desu ka?", "korean": "경찰서는 어디입니까?", "audio_path": "ja_emergency_8_d2.mp3"},
                    {"original": "緊急です。", "romaji": "Kinkyū desu.", "korean": "긴급 상황입니다.", "audio_path": "ja_emergency_9_d2.mp3"},
                    {"original": "日本語が分かりません。", "romaji": "Nihongo ga wakarimasen.", "korean": "일본어를 모릅니다.", "audio_path": "ja_emergency_10_d2.mp3"},
                    {"original": "誰か英語を話せますか？", "romaji": "Dareka Eigo o hanasemasu ka?", "korean": "누구 영어 할 수 있습니까?", "audio_path": "ja_emergency_11_d2.mp3"}
                ]
            },
            "영어": {
                "식당": [
                    {"original": "Do you have any recommendations?", "korean": "추천 메뉴가 있습니까?", "audio_path": "en_restaurant_1_d2.mp3"},
                    {"original": "Do you have vegetarian options?", "korean": "채식 메뉴가 있습니까?", "audio_path": "en_restaurant_2_d2.mp3"},
                    {"original": "I have a reservation.", "korean": "예약했습니다.", "audio_path": "en_restaurant_3_d2.mp3"},
                    {"original": "A table by the window, please.", "korean": "창가 자리 부탁드립니다.", "audio_path": "en_restaurant_4_d2.mp3"},
                    {"original": "Could I get more water, please?", "korean": "물 한 잔 더 주세요.", "audio_path": "en_restaurant_5_d2.mp3"},
                    {"original": "Is this dish spicy?", "korean": "이 요리는 맵습니까?", "audio_path": "en_restaurant_6_d2.mp3"},
                    {"original": "What do you have for dessert?", "korean": "디저트는 무엇이 있습니까?", "audio_path": "en_restaurant_7_d2.mp3"},
                    {"original": "I\'d like it to go, please.", "korean": "포장으로 부탁드립니다.", "audio_path": "en_restaurant_8_d2.mp3"},
                    {"original": "The meal was delicious, thank you.", "korean": "잘 먹었습니다, 정말 맛있었습니다.", "audio_path": "en_restaurant_9_d2.mp3"},
                    {"original": "May I have the receipt, please?", "korean": "영수증 주세요.", "audio_path": "en_restaurant_10_d2.mp3"},
                    {"original": "Can you accommodate allergies?", "korean": "알레르기 대응이 가능합니까?", "audio_path": "en_restaurant_11_d2.mp3"}
                ],
                "교통": [
                    {"original": "Where does this bus go?", "korean": "이 버스는 어디로 갑니까?", "audio_path": "en_transport_1_d2.mp3"},
                    {"original": "Which train goes to ~?", "korean": "~행 전철은 어느 것입니까?", "audio_path": "en_transport_2_d2.mp3"},
                    {"original": "What\'s the next station?", "korean": "다음 역은 어디입니까?", "audio_path": "en_transport_3_d2.mp3"},
                    {"original": "Can I use this ticket to ride?", "korean": "이 표로 탈 수 있습니까?", "audio_path": "en_transport_4_d2.mp3"},
                    {"original": "Do I need to transfer?", "korean": "환승해야 합니까?", "audio_path": "en_transport_5_d2.mp3"},
                    {"original": "How long does it take to the airport?", "korean": "공항까지 얼마나 걸립니까?", "audio_path": "en_transport_6_d2.mp3"},
                    {"original": "Is this seat taken?", "korean": "이 자리는 비어있습니까?", "audio_path": "en_transport_7_d2.mp3"},
                    {"original": "To the last stop, please.", "korean": "종점까지 부탁드립니다.", "audio_path": "en_transport_8_d2.mp3"},
                    {"original": "When is the earliest flight?", "korean": "가장 빠른 비행기는 언제입니까?", "audio_path": "en_transport_9_d2.mp3"},
                    {"original": "I\'d like to rent a car.", "korean": "렌터카를 빌리고 싶습니다만.", "audio_path": "en_transport_10_d2.mp3"},
                    {"original": "Where is this bus stop?", "korean": "이 버스 정류장은 어디입니까?", "audio_path": "en_transport_11_d2.mp3"}
                ],
                "쇼핑": [
                    {"original": "Is this made in Japan?", "korean": "이것은 일본산입니까?", "audio_path": "en_shopping_1_d2.mp3"},
                    {"original": "Do you have anything else?", "korean": "다른 것은 없습니까?", "audio_path": "en_shopping_2_d2.mp3"},
                    {"original": "What\'s the price of this?", "korean": "이것의 가격은?", "audio_path": "en_shopping_3_d2.mp3"},
                    {"original": "Where is the fitting room?", "korean": "탈의실은 어디입니까?", "audio_path": "en_shopping_4_d2.mp3"},
                    {"original": "Is this on sale?", "korean": "세일 상품입니까?", "audio_path": "en_shopping_5_d2.mp3"},
                    {"original": "Is this tax-free?", "korean": "이것은 면세 대상입니까?", "audio_path": "en_shopping_6_d2.mp3"},
                    {"original": "Can I pay by credit card?", "korean": "신용카드를 사용할 수 있습니까?", "audio_path": "en_shopping_7_d2.mp3"},
                    {"original": "Please wrap it.", "korean": "포장해 주세요.", "audio_path": "en_shopping_8_d2.mp3"},
                    {"original": "This is a gift.", "korean": "이것은 선물입니다.", "audio_path": "en_shopping_9_d2.mp3"},
                    {"original": "Thank you very much.", "korean": "감사합니다.", "audio_path": "en_shopping_10_d2.mp3"},
                    {"original": "Can I return this?", "korean": "반품할 수 있습니까?", "audio_path": "en_shopping_11_d2.mp3"}
                ],
                "긴급상황": [
                    {"original": "I\'m lost.", "korean": "길을 잃었습니다.", "audio_path": "en_emergency_1_d2.mp3"},
                    {"original": "Please help me.", "korean": "도와주세요.", "audio_path": "en_emergency_2_d2.mp3"},
                    {"original": "I lost something.", "korean": "분실물을 했습니다.", "audio_path": "en_emergency_3_d2.mp3"},
                    {"original": "I lost my passport.", "korean": "여권을 잃어버렸습니다.", "audio_path": "en_emergency_4_d2.mp3"},
                    {"original": "I\'m not feeling well.", "korean": "몸이 좋지 않습니다.", "audio_path": "en_emergency_5_d2.mp3"},
                    {"original": "Please call a doctor.", "korean": "의사를 불러주세요.", "audio_path": "en_emergency_6_d2.mp3"},
                    {"original": "Where is the embassy?", "korean": "대사관 위치는 어디입니까?", "audio_path": "en_emergency_7_d2.mp3"},
                    {"original": "Where is the police station?", "korean": "경찰서는 어디입니까?", "audio_path": "en_emergency_8_d2.mp3"},
                    {"original": "It\'s an emergency.", "korean": "긴급 상황입니다.", "audio_path": "en_emergency_9_d2.mp3"},
                    {"original": "I don\'t understand Japanese.", "korean": "일본어를 모릅니다.", "audio_path": "en_emergency_10_d2.mp3"},
                    {"original": "Does anyone here speak English?", "korean": "누구 영어 할 수 있습니까?", "audio_path": "en_emergency_11_d2.mp3"}
                ]
            }
        },
        "words": {
            "일본어": [
                {"word": "おはようございます", "romaji": "Ohayō gozaimasu", "meaning": "좋은 아침입니다", "audio_path": "ja_word_1_d2.mp3"},
                {"word": "こんばんは", "romaji": "Konbanwa", "meaning": "좋은 저녁입니다", "audio_path": "ja_word_2_d2.mp3"},
                {"word": "おやすみなさい", "romaji": "Oyasuminasai", "meaning": "안녕히 주무세요", "audio_path": "ja_word_3_d2.mp3"},
                {"word": "いただきます", "romaji": "Itadakimasu", "meaning": "잘 먹겠습니다", "audio_path": "ja_word_4_d2.mp3"},
                {"word": "ごちそうさまでした", "romaji": "Gochisōsama deshita", "meaning": "잘 먹었습니다", "audio_path": "ja_word_5_d2.mp3"},
                {"word": "いってきます", "romaji": "Ittekimasu", "meaning": "다녀오겠습니다", "audio_path": "ja_word_6_d2.mp3"},
                {"word": "いってらっしゃい", "romaji": "Itterasshai", "meaning": "다녀오세요", "audio_path": "ja_word_7_d2.mp3"},
                {"word": "ただいま", "romaji": "Tadaima", "meaning": "다녀왔습니다", "audio_path": "ja_word_8_d2.mp3"},
                {"word": "おかえりなさい", "romaji": "Okaerinasai", "meaning": "어서와요", "audio_path": "ja_word_9_d2.mp3"},
                {"word": "お元気ですか？", "romaji": "Ogenki desu ka?", "meaning": "잘 지내십니까?", "audio_path": "ja_word_10_d2.mp3"},
                {"word": "お疲れ様です", "romaji": "Otsukaresama desu", "meaning": "수고하셨습니다", "audio_path": "ja_word_11_d2.mp3"}
            ],
            "영어": [
                {"word": "Good morning", "meaning": "좋은 아침입니다", "audio_path": "en_word_1_d2.mp3"},
                {"word": "Good evening", "meaning": "좋은 저녁입니다", "audio_path": "en_word_2_d2.mp3"},
                {"word": "Good night", "meaning": "안녕히 주무세요", "audio_path": "en_word_3_d2.mp3"},
                {"word": "Enjoy your meal", "meaning": "잘 먹겠습니다", "audio_path": "en_word_4_d2.mp3"},
                {"word": "I\'m full", "meaning": "잘 먹었습니다", "audio_path": "en_word_5_d2.mp3"},
                {"word": "I\'m leaving", "meaning": "다녀오겠습니다", "audio_path": "en_word_6_d2.mp3"},
                {"word": "See you later", "meaning": "다녀오세요", "audio_path": "en_word_7_d2.mp3"},
                {"word": "I\'m home", "meaning": "다녀왔습니다", "audio_path": "en_word_8_d2.mp3"},
                {"word": "Welcome back", "meaning": "어서와요", "audio_path": "en_word_9_d2.mp3"},
                {"word": "How are you?", "meaning": "잘 지내십니까?", "audio_path": "en_word_10_d2.mp3"},
                {"word": "Good job", "meaning": "수고하셨습니다", "audio_path": "en_word_11_d2.mp3"}
            ]
        }
    }
    # 필요에 따라 day_3, day_4 등을 추가할 수 있습니다.
}

# --- 오디오 파일 생성 함수 ---
def generate_audio(text, lang, filename):
    if not os.path.exists("audio_files"): # 오디오 파일을 저장할 디렉토리 생성
        os.makedirs("audio_files")
    filepath = os.path.join("audio_files", filename)
    if not os.path.exists(filepath):
        try:
            tts = gTTS(text=text, lang=lang)
            tts.save(filepath)
        except Exception as e:
            st.error(f"오디오 생성 중 오류 발생: {e}")
            return None
    return filepath

# --- 오디오 플레이어 함수 ---
def autoplay_audio(file_path: str):
    if file_path:
        with open(file_path, "rb") as f:
            data = f.read()
            b64 = base64.b64encode(data).decode()
            md = f"""<audio autoplay="true" src="data:audio/mp3;base64,{b64}"></audio>"""
            st.markdown(md, unsafe_allow_html=True)

# --- Streamlit 앱 레이아웃 ---
st.set_page_config(layout="centered", page_title="여행 필수 문장 학습 앱", page_icon="✈️")

st.title("✈️ 여행 필수 문장 학습 앱")
st.markdown("매일 새로운 문장과 단어로 여행 준비를 시작하세요!")

# 시작 날짜 설정 (예: 2026년 5월 13일)
start_date = date(2026, 5, 13)
current_date = date.today()

# 현재 날짜에 따른 학습 단계 계산
# (현재 날짜 - 시작 날짜) + 1 로 학습 일차를 계산합니다.
# lessons 딕셔너리의 키는 'day_1', 'day_2' 형식이므로 이에 맞춰 조정합니다.
# 만약 정의된 lessons의 일차를 초과하면 마지막 일차를 반복합니다.
lesson_index = (current_date - start_date).days + 1
lesson_key = f"day_{lesson_index}"

if lesson_key not in lessons:
    # 정의된 lessons의 범위를 초과하면 마지막 lesson을 사용
    lesson_key = f"day_{len(lessons)}"

current_lesson = lessons[lesson_key]

st.sidebar.header(f"오늘의 학습: Day {lesson_index}")

# 언어 선택
selected_language = st.sidebar.radio("언어를 선택하세요:", list(current_lesson["phrases"].keys()))

# 탭 메뉴 구현
tab1, tab2 = st.tabs(["문장 학습", "단어 학습"])

with tab1:
    st.header(f"{selected_language} - 문장 학습")
    # 상황 선택
    selected_category = st.radio("상황을 선택하세요:", list(current_lesson["phrases"][selected_language].keys()), key="phrase_category")

    # 문장 표시 및 오디오 재생
    for i, phrase_data in enumerate(current_lesson["phrases"][selected_language][selected_category]):
        col1, col2 = st.columns([4, 1])
        with col1:
            st.markdown(f"### {phrase_data["original"]}")
            if selected_language == "일본어":
                st.markdown(f"<p style=\'color:gray;\'><i>{phrase_data["romaji"]}</i></p>", unsafe_allow_html=True)
            st.markdown(f"<p style=\'font-size:1.1em;\'>{phrase_data["korean"]}</p>", unsafe_allow_html=True)
        with col2:
            if st.button("듣기", key=f"phrase_{selected_language}_{selected_category}_{i}"):
                lang_code = "ja" if selected_language == "일본어" else "en"
                audio_filepath = generate_audio(phrase_data["original"], lang_code, phrase_data["audio_path"])
                autoplay_audio(audio_filepath)
        st.markdown("--- ")

with tab2:
    st.header(f"{selected_language} - 단어 학습")
    # 단어 표시 및 오디오 재생
    for i, word_data in enumerate(current_lesson["words"][selected_language]):
        col1, col2 = st.columns([4, 1])
        with col1:
            st.markdown(f"### {word_data["word"]}")
            if selected_language == "일본어":
                st.markdown(f"<p style=\'color:gray;\'><i>{word_data["romaji"]}</i></p>", unsafe_allow_html=True)
            st.markdown(f"<p style=\'font-size:1.1em;\'>{word_data["meaning"]}</p>", unsafe_allow_html=True)
        with col2:
            if st.button("듣기", key=f"word_{selected_language}_{i}"):
                lang_code = "ja" if selected_language == "일본어" else "en"
                audio_filepath = generate_audio(word_data["word"], lang_code, word_data["audio_path"])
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
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
        font-size: 1.2rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Google Fonts for Korean
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700&display=swap" rel="stylesheet">
""", unsafe_allow_html=True)

