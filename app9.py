import streamlit as st
import random

# --- ページタイトル ---
st.title("モヤモヤ変換メーカー")

# --- カスタムCSS（入力欄拡張＆ボタン改善） ---
st.markdown("""
<style>
    .stTextInput > div > div > input {
        font-size: 1.1rem;
        width: 100%;
        min-width: 320px;
        padding: 6px 10px;
    }
    .stTextInput > label {
        font-size: 1.1rem;
        font-weight: 600;
    }
    .stButton > button {
        background-color: #5c6bc0;
        color: white;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 10px;
        padding: 10px 20px;
        width: 100%;
        transition: 0.2s;
    }
    .stButton > button:hover {
        background-color: #3f51b5;
        transform: scale(1.02);
    }
</style>
""", unsafe_allow_html=True)

st.write("最近のモヤモヤを入力してみて！")

# --- 入力欄 ---
col1, col2, col3, col4 = st.columns([2,2,2,2])

with col1:
    when = st.text_input("いつ", placeholder="例：昨日の朝、テスト中、未来の金曜日 など")

with col2:
    who = st.text_input("なにが", placeholder="例：上司、猫、ロボット など")

with col3:
    where = st.text_input("どこ", placeholder="例：駅前、火星、夢の中 など")

with col4:
    what = st.text_input("なにをする", placeholder="例：笑う、逃げ出す、悟りを開く など")

# --- 助詞選択 ---
st.write("助詞を選んでください（「で」または「に」）")
particle = st.radio("どの助詞を使いますか？", ["で", "に"], horizontal=True)

# --- 固定部分選択 ---
st.write("変換しない部分を選んでください（「なにが」は常に固定です）")
fixed = st.multiselect(
    "固定する部分",
    ["いつ", "どこ", "なにをする"],
    default=[]
)

# --- 変換語録 ---
when_list = [
    "昨日", "3秒前", "永遠の過去", "給食の時間", "月が綺麗な夜", "夏のボーナス支給日",
    "テスト前夜", "夢の中で", "朝礼の途中で", "地球が止まった瞬間に", "みんなが寝静まったあと",
    "AIが反乱した日", "運命が狂ったとき", "電車が止まった瞬間", "バグった時間軸で",
    "夕立が降る頃", "誰もいない放課後", "SNSがバズった日", "冷蔵庫が喋った日",
    "Wi-Fiが消えた夜", "夏休み最終日", "スマホを忘れた朝", "神様が暇だった午後",
    "アラームが鳴らなかった朝", "空気がやけに甘い夜", "寝坊した日",
    "傘を持たなかった雨の日", "コンビニが光り輝いた夜", "全部がうまくいく前兆の日"
]

where_list = [
    "遊園地", "会議室", "宇宙船", "コンビニの前", "風呂場", "心の中", "夢の跡地",
    "メタバース", "誰かの家", "砂漠の真ん中", "校長室", "Wi-Fiが弱い部屋", "自販機の裏",
    "海辺", "トイレの個室", "図書館のすみっこ", "屋上", "エレベーターの中",
    "カフェテラス", "オンライン会議中", "おばあちゃん家", "修学旅行のバスの中",
    "深夜のファミレス", "地下通路", "公園のベンチ", "山頂", "教室の隅", "宇宙の端っこ",
    "スマホの中", "閉店間際のスーパー", "思い出の中"
]

what_list = [
    "踊り狂う", "突然叫ぶ", "カレーをこぼす", "説教される", "逃げ出す", "告白する",
    "悟りを開く", "Wi-Fiを直す", "パワポを落とす", "AIと語り合う", "上司を召喚する",
    "エラーを起こす", "くしゃみを我慢する", "世界を救う", "唐突に笑い出す",
    "空を見上げて泣く", "人生をリセットする", "バナナの皮で滑る", "知らない人に挨拶する",
    "ポエムを詠む", "スライドを間違える", "電源を落とす", "ペンを投げる",
    "サーバーを落とす", "現実逃避する", "寝落ちする", "友情を確かめ合う",
    "エアギターをする", "猫になる", "踊り出す", "呟いて消える", "転生する",
    "レポートを提出し忘れる", "青春をやり直す", "推しに遭遇する", "ドーナツを投げる",
    "AIに恋をする", "記憶を失う", "鏡に話しかける", "スイッチを押し間違える",
    "新しい世界を創る", "笑いすぎて泣く", "冷蔵庫を抱きしめる", "夢を食べる",
    "心を閉ざす", "やる気を充電する", "影と握手する", "空気を読む", "想像を現実に変える",
    "コードを書き換える", "愛を叫ぶ", "エモくなる", "雲の上を歩く", "名前を忘れる",
    "運命を信じる", "すべてを諦める", "データを削除する", "再起動する",
    "花びらを数える", "ヒントを探す", "世界線をずらす", "未来を予告する",
    "ガチャを引く", "通知を無視する", "いいねを押す", "真実を語る"
]

# --- 変換ボタン ---
if st.button("変換する"):
    if not who:
        st.warning("「なにが」は必ず入力してください！")
    else:
        new_when = when if "いつ" in fixed or not when else random.choice(when_list)
        new_where = where if "どこ" in fixed or not where else random.choice(where_list)
        new_what = what if "なにをする" in fixed or not what else random.choice(what_list)
        new_who = who  # 「なにが」は固定

        # --- 助詞を自然に処理 ---
        where_phrase = f"{new_where}{particle}" if new_where else ""
        sentence_parts = [p for p in [new_when, f"{new_who}が", where_phrase, new_what] if p]

        converted = "、".join(sentence_parts[:-1]) + ("" if len(sentence_parts) == 1 else "") + f"{sentence_parts[-1]}"
        st.success(f"変換結果\n\n{converted}")

# --- アンケートリンク ---
st.markdown("---")
st.markdown("### ご意見・ご感想はこちら！")

google_form_url = "https://docs.google.com/forms/d/e/1FAIpQLSeD3cGhZgaf22ZcINlOFFefav5nJAtCzWvkIQbI44vMJXj52A/viewform?usp=preview"  # ←ここをあなたのURLに変更！

if st.button("アンケートに回答する"):
    st.markdown(f"[Googleフォームを開く]({google_form_url})", unsafe_allow_html=True)