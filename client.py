import asyncio
import websockets


async def listen(ws):
    while True:
        msg = await ws.recv()
        print(f'\n{msg}')

async def send(ws):
    loop = asyncio.get_event_loop()
    while True:
        msg = await loop.run_in_executor(None, input)
        await ws.send(msg)

async def client():
    username = input('Enter username: ')
    uri = f'ws://localhost:8000/ws/general/{username}'
    async with websockets.connect(uri) as ws:
        print(f'Connected as {username}')
        await asyncio.gather(listen(ws), send(ws))


asyncio.run(client())