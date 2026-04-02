from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse

app = FastAPI()
connections=[]

html = """
<!DOCTYPE html>
<html>
<body>
<h2>WebSocket Test</h2>
<input id="msg" placeholder="Enter message">
<button onclick="sendMessage()">Send</button>

<div id="chat-box"></div>

<script>
    const socket = new WebSocket("ws://localhost:8000/ws");  

    socket.onmessage = function(event) {
        const p = document.createElement("p");
        p.innerText = event.data;
        document.getElementById("chat-box").appendChild(p);
    }

    function sendMessage() {
        const text = document.getElementById("msg").value;
        socket.send(text);
        document.getElementById("msg").value = "";
    }
</script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def home():
    return html

@app.websocket("/ws")  
async def chat(websocket: WebSocket):
    await websocket.accept()
    connections.append(websocket)
    try:
        while True:
            msg = await websocket.receive_text()
            for conn in connections:
                await conn.send_text(msg)
    except:
        connections.remove(websocket)

