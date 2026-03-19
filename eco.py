import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(layout="wide")

components.html("""
<!DOCTYPE html>
<html>
<head>
<style>

body {
  margin: 0;
  overflow: hidden;
  font-family: Arial;
  background: linear-gradient(#87CEEB, #ffffff);
}

/* FINAL SCREEN */
.finalScreen {
  display: none;
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(#00c6ff, #0072ff);
  justify-content: center;
  align-items: center;
  flex-direction: column;
}

/* FLOWER COLOR TEXT */
.birthdayText {
  font-size: 55px;
  font-weight: bold;
  text-align: center;

  background: linear-gradient(45deg, #ffffff, #fffacd, #ffd700, #ffa500);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;

  text-shadow: 0px 0px 10px rgba(255, 204, 0, 0.7),
               0px 0px 20px rgba(255, 153, 0, 0.6);

  animation: fadeIn 2s ease forwards;
}

/* FROM TEXT */
.fromText {
  font-size: 25px;
  color: white;
  margin-top: 10px;
}

/* PLANE */
.plane {
  position: absolute;
  top: 25%;
  left: -400px;
  font-size: 100px;
  animation: fly 4s ease forwards;
}

/* ROPE */
.rope {
  width: 4px;
  height: 120px;
  background: black;
  margin: auto;
}

/* GIFT */
.gift {
  font-size: 80px;
  cursor: pointer;
  animation: bounce 2s infinite;
}

/* ANIMATIONS */
@keyframes fly {
  0% { left: -400px; }
  100% { left: 40%; }
}

@keyframes bounce {
  0%,100% { transform: translateY(0); }
  50% { transform: translateY(-15px); }
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

/* CONFETTI */
.confetti {
  position: fixed;
  width: 10px;
  height: 10px;
  background: red;
  top: -10px;
  animation: fall 5s linear infinite;
}

@keyframes fall {
  to {
    transform: translateY(100vh);
  }
}

</style>
</head>

<body>

<!-- PLANE + GIFT -->
<div class="plane" id="plane">
  ✈️
  <div class="rope"></div>
  <div class="gift" onclick="openGift()">🎁</div>
</div>

<!-- FINAL SCREEN -->
<div class="finalScreen" id="final">
  <div class="birthdayText">🎉 Happy Birthday Komal 🎂💖</div>
  <div class="fromText">From Gurshan 💙</div>
</div>

<script>

/* OPEN GIFT */
function openGift() {
  document.getElementById("plane").style.display = "none";
  document.getElementById("final").style.display = "flex";
  startConfetti();
}

/* CONFETTI EFFECT */
function startConfetti() {
  for (let i = 0; i < 50; i++) {
    let conf = document.createElement("div");
    conf.className = "confetti";
    conf.style.left = Math.random() * 100 + "vw";
    conf.style.backgroundColor = 
      ["red","yellow","blue","pink","orange"][Math.floor(Math.random()*5)];
    conf.style.animationDuration = (Math.random() * 3 + 2) + "s";
    document.body.appendChild(conf);
  }
}

</script>

</body>
</html>
""", height=650)
