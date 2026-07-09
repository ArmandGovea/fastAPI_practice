import os
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from connection_manager import manager


app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.get('/')
async def get_home():
    return FileResponse(os.path.join(BASE_DIR, 'static', 'index.html'))


@app.websocket('/ws/{room}/{username}')
async def websocket_endpoint(websocket: WebSocket, room: str, username: str):
    await manager.connect(websocket, room)
    await manager.broadcast(f'<> {username} joined room "{room}"', room)

    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(f'{username}: {data}', room)
    
    except WebSocketDisconnect:
        manager.disconnect(websocket, room)
        await manager.broadcast(f'-- {username} left room "{room}"', room)