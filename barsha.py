import os
from flask import Flask, render_template, request, send_from_directory
from flask_socketio import SocketIO, emit, join_room

app = Flask(__name__)
socketio = SocketIO(app)
UPLOAD_FOLDER = 'uploads'

html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Barsha Chat</title>
    <style>
        body { background: #0a0c12; color: #e6edf3; font-family: sans-serif; margin: 0; display: flex; align-items: center; justify-content: center; height: 100vh; }
        .card { background: #161b22; padding: 40px 30px; border-radius: 20px; width: 320px; border: 1px solid #30363d; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }
        h1 { color: #00f2ff; font-size: 28px; letter-spacing: 2px; margin: 0 0 10px 0; }
        h1 span { color: white; }
        p { color: #8b949e; font-size: 13px; margin-bottom: 30px; }
        label { display: block; font-size: 11px; color: #8b949e; margin-bottom: 8px; text-transform: uppercase; font-weight: bold; }
        input { width: 100%; padding: 14px; background: #0d1117; border: 1px solid #30363d; border-radius: 10px; color: white; margin-bottom: 25px; box-sizing: border-box; outline: none; }
        input:focus { border-color: #00f2ff; }
        button { width: 100%; padding: 15px; background: #00f2ff; border: none; border-radius: 10px; font-weight: bold; cursor: pointer; text-transform: uppercase; color: #000; font-size: 14px; }
        
        #chat-ui { display: none; width: 100%; height: 100vh; flex-direction: column; background: #0d1117; }
        .header { background: #161b22; padding: 15px; border-bottom: 1px solid #30363d; text-align: center; color: #00f2ff; font-weight: bold; font-size: 18px; }
        #messages { flex: 1; overflow-y: auto; padding: 20px; display: flex; flex-direction: column; gap: 10px; }
        .msg-box { background: #161b22; padding: 12px; border-radius: 12px; border: 1px solid #30363d; max-width: 80%; }
        .input-bar { background: #161b22; padding: 15px; display: flex; gap: 10px; border-top: 1px solid #30363d; }
    </style>
</head>
<body>
    <div class="card" id="login-screen">
        <h1>[ BAR<span>SHA</span> ]</h1>
        <p>Enter a shared password to join the same room</p>
        <label>Username</label>
        <input type="text" id="user" placeholder="e.g. Shivam">
        <label>Password (Room Code)</label>
        <input type="password" id="room" placeholder="••••••••">
        <button onclick="join()">CONNECT &nbsp; &rarr;</button>
    </div>

    <div id="chat-ui">
        <div class="header">BARSHA PRIVATE ROOM</div>
        <div id="messages"></div>
        <div class="input-bar">
            <input type="text" id="m-input" style="margin:0;" placeholder="Message...">
            <button onclick="send()" style="width:80px; padding:10px;">SEND</button>
        </div>
    </div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.1/socket.io.js"></script>
    <script>
        var socket = io();
        var username, room;

        function join() {
            username = document.getElementById('user').value;
            room = document.getElementById('room').value;
            if(username && room) {
                socket.emit('join', {user: username, room: room});
                document.getElementById('login-screen').style.display = 'none';
                document.getElementById('chat-ui').style.display = 'flex';
            }
        }

        function send() {
            var msg = document.getElementById('m-input').value;
            if(msg) {
                socket.emit('message', {msg: msg, user: username, room: room});
                document.getElementById('m-input').value = '';
            }
        }

        socket.on('chat_msg', function(data) {
            var div = document.getElementById('messages');
            div.innerHTML += '<div class="msg-box"><b>'+data.user+':</b><br>'+data.msg+'</div>';
            div.scrollTop = div.scrollHeight;
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return html_code

@socketio.on('join')
def on_join(data):
    join_room(data['room'])

@socketio.on('message')
def handle_msg(data):
    emit('chat_msg', data, room=data['room'])

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)
