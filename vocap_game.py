import time
import streamlit as st

st.title("⏱️ เกมเติมศัพท์จับเวลา")

TIME_LIMIT = 90  # เวลาเล่น (วินาที)

# คลังคำถาม: (ประโยคคำถาม, คำตอบ)
questions = [
    ("I write with a `p _ n c _ l`. ✏️", "pencil"),
    ("She signs her name with a blue `p _ n`. 🖊️", "pen"),
    ("Use a `r _ l _ r` to draw a straight line. 📏", "ruler"),
    ("There are many `b _ _ k s` in the library. 📚", "books"),
    ("My father drives a red `c _ r`. 🚗", "car"),
    ("An `a _ _ l e` a day keeps the doctor away. 🍎", "apple"),
    ("I call my mom on my `p h _ n _`. 📱", "phone"),
    ("A ripe `m _ n g o` is sweet and yellow. 🥭", "mango"),
    ("There is a red `c h _ r r y` on the cake. 🍒", "cherry"),
    ("Monkeys like to eat a `b _ n _ n a`. 🍌", "banana"),
]


# 📌 ฟังก์ชันเคลียร์ค่าเมื่อกดปุ่มเริ่มใหม่
def reset_game():
    for i in range(len(questions)):
        st.session_state[f"ans{i}"] = ""  # เคลียร์ทุกช่อง
    st.session_state.start = time.time()  # เริ่มเวลาใหม่
    st.session_state.is_ended = False


# 📌 ฟังก์ชัน MessageBox (Dialog)
@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(answers):
    name = st.session_state.get("player_name", "").strip()
    st.subheader(f"👤 ผู้เล่น: {name or 'ไม่ระบุชื่อ'}")
    score = 0

    for number, (user_answer, (_, correct)) in enumerate(zip(answers, questions), start=1):
        u_ans = user_answer.strip().lower()
        if u_ans == correct:
            st.success(f"✅ ข้อ {number}: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ {number}: ยังไม่ถูกต้อง (คุณตอบ '{u_ans}')")

    st.info(f"🏆 ได้คะแนนรวม: {score} / {len(questions)} คะแนน")

    if score == len(questions):
        st.balloons()
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")


# ช่องใส่ชื่อผู้เล่น
st.text_input("👤 ชื่อผู้เล่น", key="player_name")

# 1. ปุ่มเริ่มเล่นเกม
st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

# 2. แถบแสดงเวลานับถอยหลัง
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(TIME_LIMIT - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.warning("⌛ หมดเวลา!")

playing = "start" in st.session_state and not st.session_state.get("is_ended", False)

st.divider()

# 3. ช่องรับคำตอบ (สร้างด้วยลูป)
answers = []
for i, (text, _) in enumerate(questions):
    answer = st.text_input(f"ข้อ {i + 1}: {text}", key=f"ans{i}", disabled=not playing)
    answers.append(answer)

# 4. ปุ่มส่งคำตอบ
if playing:
    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

# 5. แสดง Dialog ผลลัพธ์
if st.session_state.get("is_ended", False):
    show_result_dialog(answers)

st.divider()
st.write("นางสาวรวิพร คำวงศ์ษา เลขที่ 12 ม.4/5")

# อัปเดตเวลาทุก 1 วินาที (อยู่ท้ายสุด เพื่อให้ชื่อแสดงระหว่างเล่นด้วย)
if playing:
    time.sleep(1)
    st.rerun()
