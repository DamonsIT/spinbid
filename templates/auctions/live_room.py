<!DOCTYPE html>
<html>
<head>
    <title>Live Auction Room</title>

    <!-- Spotlight + Popup CSS -->
    <link rel="stylesheet" href="/static/css/spotlight.css">
    <link rel="stylesheet" href="/static/css/popup_animations.css">

    <style>
        body {
            background: #111;
            color: white;
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
        }

        #video-container {
            position: relative;
            width: 100%;
            max-width: 900px;
            margin: 20px auto;
        }

        #liveVideo {
            width: 100%;
            border-radius: 10px;
            background: black;
        }

        /* Wheel overlay */
        #wheel-overlay {
            position: absolute;
            top: 20px;
            right: 20px;
            width: 200px;
            height: 200px;
            display: none;
            z-index: 10;
        }

        /* Popup overlay */
        #popup-overlay {
            position: absolute;
            bottom: 20px;
            left: 50%;
            transform: translateX(-50%);
            z-index: 20;
            display: none;
        }

        #win-popup {
            padding: 20px;
            background: #ff0000;
            color: white;
            font-size: 24px;
            border-radius: 10px;
            text-align: center;
            display: none;
            position: relative;
            overflow: hidden;
        }

        .confetti {
            position: absolute;
            width: 10px;
            height: 10px;
            background: white;
            opacity: 0;
        }

        /* Host control panel */
        #host-controls {
            position: fixed;
            top: 20px;
            left: 20px;
            background: rgba(0,0,0,0.7);
            padding: 15px;
            border-radius: 10px;
            color: white;
            z-index: 9999;
            width: 200px;
        }

        #host-controls button,
        #host-controls input {
            width: 100%;
            margin: 5px 0;
            padding: 8px;
            border: none;
            background: #444;
            color: white;
            border-radius: 5px;
        }

        #host-controls button:hover {
            background: #666;
        }

        /* Team board overlay */
        #team-board-overlay {
            position: absolute;
            top: 20px;
            left: 20px;
            width: 300px;
            height: 400px;
            background: rgba(0,0,0,0.6);
            border-radius: 10px;
            overflow: hidden;
            z-index: 40;
            display: none;
        }
    </style>
</head>

<body>

<h1 style="text-align:center; margin-top:10px;">Live Auction Room</h1>

<!-- HOST CONTROL PANEL -->
{% if request.user.is_staff %}
<div id="host-controls">
    <h3>Host Controls</h3>

    <button onclick="showWheel()">Show Wheel</button>
    <button onclick="hideWheel()">Hide Wheel</button>
    <button onclick="spinWheel()">Spin Wheel</button>

    <hr>

    <button onclick="toggleTeamBoard()">Toggle Team Board</button>

    <hr>

    <form action="/auctions/assign-team/" method="POST">
        {% csrf_token %}
        <input type="text" name="username" placeholder="Username">
        <input type="text" name="team" id="teamInput" placeholder="Team">
        <button type="submit">Assign Team</button>
    </form>

    <hr>

    <button onclick="triggerSpotlight()">Card Hit Spotlight</button>

    <hr>

    <button onclick="toggleChat()">Toggle Chat</button>
    <button onclick="toggleFullscreen()">Fullscreen</button>
</div>
{% endif %}

<div id="video-container">

    <!-- LIVE CAMERA -->
    <video id="liveVideo" autoplay playsinline></video>

    <!-- WHEEL OVERLAY -->
    <div id="wheel-overlay">
        <iframe src="/auctions/teams/spin/" style="width:200px; height:200px; border:none;"></iframe>
    </div>

    <!-- POPUP OVERLAY -->
    <div id="popup-overlay">
        <div id="win-popup">
            <div class="confetti"></div>
            <div class="confetti"></div>
            <div class="confetti"></div>
            <div class="confetti"></div>
            <div class="confetti"></div>
        </div>
    </div>

    <!-- TEAM BOARD OVERLAY -->
    <div id="team-board-overlay">
        <iframe src="/auctions/team-board/" style="width:100%; height:100%; border:none;"></iframe>
    </div>

    <!-- CARD HIT SPOTLIGHT -->
    <div id="spotlight-overlay">
        <div id="spotlight-box">
            <div id="spotlight-text">BIG HIT!</div>
        </div>
    </div>

</div>

<!-- CHAT BOX BELOW VIDEO -->
<div id="chat-box" style="width:100%; max-width:900px; margin:20px auto;">
    <iframe src="/auctions/chat/" style="width:100%; height:300px; border:none;"></iframe>
</div>

<!-- CAMERA SCRIPT -->
<script>
navigator.mediaDevices.getUserMedia({ video: true, audio: true })
    .then(stream => {
        document.getElementById("liveVideo").srcObject = stream;
    })
    .catch(err => {
        console.error("Camera error:", err);
    });
</script>

<!-- POPUP LOGIC -->
<script src="/static/js/popup.js"></script>

<!-- HOST CONTROL FUNCTIONS -->
<script>
function showWheel() {
    document.getElementById("wheel-overlay").style.display = "block";
}

function hideWheel() {
    document.getElementById("wheel-overlay").style.display = "none";
}

function spinWheel() {
    const iframe = document.querySelector("#wheel-overlay iframe");
    iframe.contentWindow.location.reload();
}

function toggleTeamBoard() {
    const board = document.getElementById("team-board-overlay");
    board.style.display = (board.style.display === "none") ? "block" : "none";
}

function toggleChat() {
    const chat = document.getElementById("chat-box");
    chat.style.display = (chat.style.display === "none") ? "block" : "none";
}

function toggleFullscreen() {
    const elem = document.documentElement;
    if (!document.fullscreenElement) {
        elem.requestFullscreen();
    } else {
        document.exitFullscreen();
    }
}

function triggerSpotlight() {
    const overlay = document.getElementById("spotlight-overlay");
    overlay.style.display = "flex";

    setTimeout(() => {
        overlay.style.display = "none";
    }, 2500);
}
</script>

<!-- POPUP AFTER ASSIGNMENT -->
{% if request.session.popup_message %}
<script>
showPopup("#00cc00", "{{ request.session.popup_message }}");
</script>
{% endif %}

</body>
</html>
