import streamlit as st
import random
import time

# --- タイトルと設定 ---
st.set_page_config(page_title="Anti Aging かけ算九九", layout="centered")
st.title("🧠 Anti Aging かけ算九九 Web版")

# --- セッションステート（変数の保存場所）の初期化 ---
# これがないと、ボタンを押すたびに点数がリセットされてしまいます
if 'started' not in st.session_state:
    st.session_state.started = False
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'a' not in st.session_state:
    st.session_state.a = random.randint(1, 9)
if 'b' not in st.session_state:
    st.session_state.b = random.randint(1, 9)
if 'message' not in st.session_state:
    st.session_state.message = "スタートボタンを押してね！"
if 'start_time' not in st.session_state:
    st.session_state.start_time = None

# --- ゲームのリセット関数 ---
def reset_game():
    st.session_state.score = 0
    st.session_state.started = True
    st.session_state.start_time = time.time()
    st.session_state.message = "がんばってください！"
    generate_new_question()

# --- 新しい問題を作る関数 ---
def generate_new_question():
    st.session_state.a = random.randint(1, 9)
    st.session_state.b = random.randint(1, 9)

# --- 答え合わせの関数 ---
def check_answer():
    # ユーザーの入力値を取得
    user_ans = st.session_state.user_input
    
    # 時間切れチェック
    elapsed_time = time.time() - st.session_state.start_time
    if elapsed_time > 60:
        st.session_state.started = False
        st.session_state.message = f"⏰ 時間切れ！ 1分間のスコア: {st.session_state.score}点"
        return

    # 正誤判定
    correct_ans = st.session_state.a * st.session_state.b
    
    if user_ans == correct_ans:
        st.session_state.score += 1
        st.session_state.message = "⭕ 素晴らしい！正解です！！"
    else:
        st.session_state.message = f"❌ 残念！正解は {correct_ans} です！"
    
    # 次の問題へ
    generate_new_question()

# --- 画面表示部分 ---

# 1. スタート画面 / 結果画面
if not st.session_state.started:
    st.markdown(f"### {st.session_state.message}")
    if st.button("スタート (60秒チャレンジ)", type="primary"):
        reset_game()
        st.rerun()

# 2. ゲームプレイ画面
else:
    # 残り時間の計算と表示
    elapsed = time.time() - st.session_state.start_time
    remaining = 60 - int(elapsed)
    
    if remaining <= 0:
        st.session_state.started = False
        st.session_state.message = f"⏰ 終了！ 結果: {st.session_state.score}問 正解でした！"
        st.rerun()
    
    # 現在の状況表示
    st.progress(max(0, remaining) / 60, text=f"残り時間: 約{remaining}秒")
    st.metric(label="現在のスコア", value=f"{st.session_state.score} 問")
    
    st.divider()
    
    # 問題表示（大きく表示）
    st.markdown(f"<h1 style='text-align: center;'>{st.session_state.a} × {st.session_state.b} ＝ ？</h1>", unsafe_allow_html=True)

    # 入力フォーム
    # clear_on_submit=True にすると、Enterキーを押した後に数字が消えて便利です
    with st.form(key='ans_form', clear_on_submit=True):
        st.number_input("答えを入力:", key='user_input', step=1, min_value=0)
        submit_btn = st.form_submit_button("答え合わせ", on_click=check_answer)

    # 結果メッセージの表示
    st.info(st.session_state.message)

    # ゲーム中断ボタン
    if st.button("リセット"):
        st.session_state.started = False
        st.rerun()