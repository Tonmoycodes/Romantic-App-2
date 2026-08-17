import streamlit as st
import random


# =========================================================
# PAGE SETTINGS
# =========================================================

st.set_page_config(
    page_title="For My Baby ❤️",
    page_icon="💗",
    layout="centered"
)


# =========================================================
# ROMANTIC CSS
# =========================================================

st.markdown(
    """
    <style>

    /* -------------------------
       MAIN BACKGROUND
    ------------------------- */

    .stApp {
        background: linear-gradient(
            135deg,
            #ffe6f2,
            #ffd1e6,
            #fff0f7
        );
    }


    /* -------------------------
       REMOVE TOP SPACE
    ------------------------- */

    .block-container {
        padding-top: 2rem;
        padding-bottom: 4rem;
    }


    /* -------------------------
       MAIN TITLE
    ------------------------- */

    .main-title {
        text-align: center;
        color: #d63384;
        font-size: 48px;
        font-weight: bold;
        margin-bottom: 5px;
        text-shadow: 0px 3px 10px rgba(214, 51, 132, 0.25);
    }


    /* -------------------------
       SUBTITLE
    ------------------------- */

    .subtitle {
        text-align: center;
        color: #9c2766;
        font-size: 20px;
        margin-bottom: 30px;
    }


    /* -------------------------
       FLOATING HEARTS
    ------------------------- */

    .heart {
        position: fixed;
        bottom: -50px;
        font-size: 25px;
        animation: float 8s linear infinite;
        opacity: 0.8;
        z-index: 999;
        pointer-events: none;
    }

    .heart1 {
        left: 10%;
        animation-delay: 0s;
    }

    .heart2 {
        left: 25%;
        animation-delay: 2s;
    }

    .heart3 {
        left: 45%;
        animation-delay: 4s;
    }

    .heart4 {
        left: 65%;
        animation-delay: 1s;
    }

    .heart5 {
        left: 85%;
        animation-delay: 3s;
    }

    @keyframes float {

        0% {
            transform: translateY(0) scale(1);
            opacity: 0;
        }

        20% {
            opacity: 1;
        }

        80% {
            opacity: 1;
        }

        100% {
            transform: translateY(-110vh) scale(1.5);
            opacity: 0;
        }
    }


    /* -------------------------
       BUTTONS
    ------------------------- */

    .stButton > button {
        width: 100%;
        background: linear-gradient(
            90deg,
            #ff4d94,
            #d63384
        );

        color: white;

        border: 2px solid #ff80b5;

        border-radius: 25px;

        padding: 12px;

        font-size: 17px;

        font-weight: bold;

        box-shadow:
            0px 5px 15px
            rgba(214, 51, 132, 0.3);

        transition: all 0.3s ease;
    }


    .stButton > button:hover {
        transform: scale(1.03);

        background: linear-gradient(
            90deg,
            #d63384,
            #ff4d94
        );

        box-shadow:
            0px 8px 25px
            rgba(214, 51, 132, 0.5);
    }


    /* -------------------------
       MESSAGE CARD
    ------------------------- */

    .love-message {
        background: rgba(255, 255, 255, 0.85);

        border: 2px solid #f783ac;

        border-radius: 20px;

        padding: 30px;

        margin-top: 30px;

        color: #7a2048;

        font-size: 20px;

        line-height: 1.7;

        text-align: center;

        box-shadow:
            0px 8px 25px
            rgba(214, 51, 132, 0.15);
    }


    /* -------------------------
       FINAL LOVE SCREEN
    ------------------------- */

    .final-love {
        background: rgba(255, 255, 255, 0.85);

        border: 2px solid #f783ac;

        border-radius: 25px;

        text-align: center;

        padding: 50px 25px;

        margin-top: 35px;

        box-shadow:
            0px 10px 30px
            rgba(214, 51, 132, 0.2);
    }


    .final-love h1 {
        font-size: 50px;

        color: #d63384;

        text-shadow:
            0px 5px 20px
            rgba(214, 51, 132, 0.35);

        margin-bottom: 25px;
    }


    .final-love p {
        font-size: 22px;

        color: #9c2766;

        line-height: 1.7;
    }


    .final-hearts {
        font-size: 45px;
        margin-top: 25px;
    }


    /* -------------------------
       SMALL FOOTER
    ------------------------- */

    .footer {
        text-align: center;

        color: #b02a6b;

        font-size: 14px;

        margin-top: 40px;

        opacity: 0.8;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# FLOATING HEARTS
# =========================================================

st.markdown(
    """
    <div class="heart heart1">❤️</div>
    <div class="heart heart2">💗</div>
    <div class="heart heart3">💕</div>
    <div class="heart heart4">💖</div>
    <div class="heart heart5">💗</div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# TITLE
# =========================================================

st.markdown(
    '<div class="main-title">💌 Open When...</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">A little something for my Pari baby ❤️</div>',
    unsafe_allow_html=True
)


# =========================================================
# REPLIES
# =========================================================

# -------------------------
# MISS ME
# -------------------------

miss_me_1 = (
    "Baby, if you're missing me right now, just remember that somewhere, "
    "I'm probably thinking about you too. ❤️ I wish I could be there beside "
    "you, but until then, consider this a little hug from me. 🫂"
)

miss_me_2 = (
    "Hey baby ❤️ I know you miss me, but don't let the distance make you sad. "
    "Close your eyes for a second and imagine me sitting right beside you, "
    "annoying you like always. 😂❤️"
)

miss_me_3 = (
    "Baby, I wish I could magically appear beside you whenever you miss me. "
    "Until science figures that out, here's a reminder: you're loved, "
    "you're special to me, and I'm always just a message away. ❤️"
)


# -------------------------
# SAD
# -------------------------

sad_1 = (
    "Baby, I'm sorry you're feeling sad. 🫂 You don't have to pretend to be "
    "okay all the time. Take your time, breathe, and remember that you don't "
    "have to face everything alone. ❤️"
)

sad_2 = (
    "Hey baby ❤️ Whatever happened, this feeling won't last forever. "
    "Be gentle with yourself today. And if you need someone to listen, "
    "you know where to find me. 🫂"
)

sad_3 = (
    "Baby, here's your reminder to take a deep breath. 🌸 You are stronger "
    "than you think, and one bad moment doesn't define your whole day. "
    "Now give yourself a little smile for me. ❤️"
)


# -------------------------
# ANGRY
# -------------------------

angry_1 = (
    "Baby, if you're angry at me right now... okay, I'll accept my punishment. "
    "😭😂 But before you completely cancel me, please know that hurting you "
    "was never my intention. ❤️"
)

angry_2 = (
    "Okay baby, I know you're angry. 😔 I'm not going to argue with your "
    "feelings. Take your time, calm down, and when you're ready, let's talk "
    "properly. I care about you more than winning an argument. ❤️"
)

angry_3 = (
    "Baby, if I messed up, I'm sorry. ❤️ I may not always get everything right, "
    "but I never want an argument to make you feel like you're not important "
    "to me. Now... can I have a tiny bit of forgiveness? 🥺"
)


# -------------------------
# SMILE
# -------------------------

smile_1 = (
    "Baby! 🥰 You opened this because you need a smile, so here's your "
    "official reminder: you're ridiculously cute when you smile. "
    "Now smile. That's an order. 😂❤️"
)

smile_2 = (
    "Hey baby ❤️ Forget whatever is bothering you for a moment. "
    "Imagine me standing in front of you doing the stupidest dance "
    "imaginable just to make you laugh. 😂💃"
)

smile_3 = (
    "Baby, here's a virtual hug 🫂, a forehead kiss 😘, and one extremely "
    "silly reminder: no matter how serious life gets, there will always be "
    "someone willing to embarrass himself just to see you smile. ❤️"
)


# -------------------------
# SLEEP
# -------------------------

sleep_1 = (
    "Good night, baby. 🌙❤️ I hope you sleep peacefully tonight. "
    "Forget everything that happened today and let tomorrow take care of "
    "itself. Sweet dreams. 🫂"
)

sleep_2 = (
    "Baby, put your phone down after reading this. 😌 Close your eyes, "
    "relax, and remember one nice moment from today. "
    "Good night, beautiful. ❤️🌙"
)

sleep_3 = (
    "Good night baby ❤️ If I could, I'd give you a goodnight hug right now. "
    "Until then, imagine one from me. Sleep well, dream happy, and wake up "
    "with that beautiful smile tomorrow. 🌙🥰"
)


# -------------------------
# HAPPY
# -------------------------

happy_1 = (
    "BABY IS HAPPY! 🎉❤️ Okay, this is officially my favorite version of you. "
    "Whatever made you happy today, I hope it stays with you for a long, "
    "long time. 🥰"
)

happy_2 = (
    "Hey baby! 🥳 Seeing you happy makes me happy too. So enjoy this moment, "
    "laugh as much as you can, and don't forget to share some of that "
    "happiness with me! ❤️"
)

happy_3 = (
    "Baby, I'm so glad you're happy! 🥰 Keep that smile going because you "
    "deserve all the beautiful moments coming your way. "
    "Now go celebrate properly! 🎉❤️"
)


# =========================================================
# SESSION STATE
# =========================================================

if "message" not in st.session_state:
    st.session_state.message = None

if "final" not in st.session_state:
    st.session_state.final = False


# =========================================================
# OPEN WHEN SECTION
# =========================================================

st.markdown(
    '<div class="subtitle">Choose an envelope, baby 💌</div>',
    unsafe_allow_html=True
)


# =========================================================
# BUTTONS
# =========================================================

col1, col2 = st.columns(2)


with col1:

    if st.button(
        "💌 Open when you miss me",
        use_container_width=True
    ):
        st.session_state.message = random.choice(
            [
                miss_me_1,
                miss_me_2,
                miss_me_3
            ]
        )

        st.session_state.final = False


    if st.button(
        "😔 Open when you're sad",
        use_container_width=True
    ):
        st.session_state.message = random.choice(
            [
                sad_1,
                sad_2,
                sad_3
            ]
        )

        st.session_state.final = False


    if st.button(
        "😡 Open when you're angry at me",
        use_container_width=True
    ):
        st.session_state.message = random.choice(
            [
                angry_1,
                angry_2,
                angry_3
            ]
        )

        st.session_state.final = False


with col2:

    if st.button(
        "🥰 Open when you need a smile",
        use_container_width=True
    ):
        st.session_state.message = random.choice(
            [
                smile_1,
                smile_2,
                smile_3
            ]
        )

        st.session_state.final = False


    if st.button(
        "🌙 Open before sleeping",
        use_container_width=True
    ):
        st.session_state.message = random.choice(
            [
                sleep_1,
                sleep_2,
                sleep_3
            ]
        )

        st.session_state.final = False


    if st.button(
        "🎉 Open when you're happy",
        use_container_width=True
    ):
        st.session_state.message = random.choice(
            [
                happy_1,
                happy_2,
                happy_3
            ]
        )

        st.session_state.final = False


# =========================================================
# SHOW MESSAGE
# =========================================================

if st.session_state.message:

    st.markdown(
        f"""
        <div class="love-message">
            💗 {st.session_state.message}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")


    # =====================================================
    # ONE MORE THING
    # =====================================================

    if st.button(
        "💖 One More Thing...",
        use_container_width=True
    ):
        st.session_state.final = True


# =========================================================
# FINAL I LOVE YOU SCREEN
# =========================================================

if st.session_state.final:

    st.balloons()

    st.markdown(
"""<div class="final-love">
<h1>❤️ I LOVE YOU, BABY ❤️</h1>

<p>
No matter what mood you're in,<br>
no matter what day it is,<br>
and no matter how far apart we are...
</p>

<p>
<b>You will always have a special place in my heart. 💗</b>
</p>

<div class="final-hearts">
🫂 💕 🌹 💖 🌙
</div>

</div>""",
        unsafe_allow_html=True
    )