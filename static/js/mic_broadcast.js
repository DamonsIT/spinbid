/*
    mic_broadcast.js
    HOST-ONLY MICROPHONE BROADCASTER
    Sends audio to all viewers using WebRTC + WebSocket signaling
*/

console.log("Mic broadcaster loaded (host only)");

const micSocket = new WebSocket("wss://" + window.location.host + "/ws/mic/");

let pc = new RTCPeerConnection({
    iceServers: [
        { urls: ["stun:stun.l.google.com:19302"] }
    ]
});

// Send ICE candidates to viewers
pc.onicecandidate = (event) => {
    if (event.candidate) {
        micSocket.send(JSON.stringify({
            candidate: event.candidate
        }));
    }
};

// When a viewer sends an answer, apply it
micSocket.onmessage = async (event) => {
    const data = JSON.parse(event.data);

    if (data.answer) {
        try {
            await pc.setRemoteDescription(data.answer);
        } catch (err) {
            console.error("Error applying viewer answer:", err);
        }
    }

    if (data.candidate) {
        try {
            await pc.addIceCandidate(data.candidate);
        } catch (err) {
            console.error("Error adding ICE candidate:", err);
        }
    }
};

// Start microphone capture
async function startMicBroadcast() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });

        // Add audio tracks to WebRTC connection
        stream.getTracks().forEach(track => pc.addTrack(track, stream));

        // Create offer for viewers
        const offer = await pc.createOffer();
        await pc.setLocalDescription(offer);

        // Send offer to all viewers
        micSocket.send(JSON.stringify({
            offer: offer
        }));

        console.log("Microphone broadcast started");

    } catch (err) {
        console.error("Mic error:", err);
    }
}

// Start broadcasting as soon as WebSocket connects
micSocket.onopen = () => {
    console.log("Mic WebSocket connected");
    startMicBroadcast();
};
