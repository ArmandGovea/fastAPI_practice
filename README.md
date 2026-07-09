# Wavelength Chat

A modern real-time chat application built with FastAPI and WebSockets. Features multiple chat rooms, instant message broadcasting, and both web and command-line interfaces. Connect with others in dedicated chat rooms with a sleek, responsive user interface.

Perfect for learning WebSocket programming, real-time communication, and FastAPI development.

---

## Features

- Real-time WebSocket messaging
- Multiple chat rooms with independent conversations
- Web interface with modern UI (HTML/CSS/JavaScript)
- Command-line client for terminal-based chatting
- Connection management for active users
- Join/leave notifications
- Responsive design for desktop and mobile
- Instant message broadcasting
- Username support for message identification
- Clean, intuitive interface

---

## Tech Stack

- FastAPI (Python web framework)
- WebSockets (real-time bidirectional communication)
- HTML5, CSS3, JavaScript (web frontend)
- Python 3.8+ (CLI client)
- Uvicorn (ASGI server)

---

## Requirements

Python 3.8 or higher with the following packages:

```
fastapi
uvicorn
websockets
```

---

## Installation

1. Clone the repository:
```bash
git clone https://github.com/ArmandGovea/fastAPI_practice.git
cd fastAPI_practice
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install fastapi uvicorn websockets
```

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The server will start at `http://localhost:8000`

Optionally, specify a custom host and port:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

---

## Usage

### Web Interface

1. Open your browser and navigate to `http://localhost:8000`
2. Enter your username
3. Select or create a chat room
4. Start chatting in real-time
5. See other users join and leave in real-time

### Command-Line Client

1. Start the FastAPI server (see above)
2. In another terminal, run the client:

```bash
python client.py
```

3. Enter your username when prompted
4. Type messages and press Enter to send
5. See incoming messages from other users in real-time

---

## Project Structure

```
fastAPI/
├── main.py                 # FastAPI application and WebSocket endpoint
├── connection_manager.py   # WebSocket connection management
├── client.py              # Python CLI client
└── static/
    └── index.html         # Web interface (HTML/CSS/JavaScript)
```

---

## How It Works

WebSocket Connection Flow

1. Client connects to WebSocket endpoint: `/ws/{room}/{username}`
2. Server accepts connection and stores it in ConnectionManager
3. Broadcast notification that user joined the room
4. Server listens for messages from client

Message Broadcasting

1. User sends a message through WebSocket
2. Server receives the message
3. Server broadcasts message to all connections in that room
4. All users in the room receive the message instantly

Room Management

- Each room is isolated (messages don't cross rooms)
- Users can join multiple rooms (requires multiple connections)
- Rooms are created dynamically when first user joins
- Rooms are deleted when last user leaves

Connection Management

ConnectionManager class handles:
- Storing active connections per room
- Adding new connections
- Removing disconnected connections
- Broadcasting messages to all connections in a room

---

## API Endpoints

GET /

Returns the web interface (index.html)

WebSocket /ws/{room}/{username}

Real-time messaging endpoint

Parameters:
- room: Chat room name (string)
- username: User's display name (string)

Example: ws://localhost:8000/ws/general/john

---

## Message Format

Server to Client

Broadcast format:
```
<> username joined room "roomname"
username: message content
-- username left room "roomname"
```

Client to Server

Plain text messages:
```
message content
```

---

## Chat Rooms

Creating Rooms

Just use a new room name when connecting:
- ws://localhost:8000/ws/general/alice
- ws://localhost:8000/ws/random/bob

Predefined Room Ideas

- general: Main chat room
- random: Off-topic conversations
- announcements: Important updates
- support: Help and questions
- projects: Project discussions

---

## Customization

Server Port

Change the port in the startup command:

```bash
uvicorn main:app --port 9000
```

Room Names

Use any string for room names in the WebSocket URI

Default Room (Client)

Edit the default room in client.py:

```python
uri = f'ws://localhost:8000/ws/general/{username}'
# Change 'general' to your preferred default room
```

Web Interface Theme

Edit CSS variables in index.html style section:

```css
:root {
  --bg-deep: #0e1a1f;
  --amber: #ffb454;
  --cream: #eee8de;
  --online: #6fcf97;
}
```

---

## Troubleshooting

Problem: "ModuleNotFoundError: No module named 'fastapi'"

Solution: Install FastAPI and dependencies:

```bash
pip install fastapi uvicorn websockets
```

---

Problem: Connection refused on localhost:8000

Solution:
- Make sure FastAPI server is running: `uvicorn main:app --reload`
- Check that nothing else is using port 8000
- If needed, use a different port: `uvicorn main:app --port 9000`

---

Problem: Messages not appearing in chat

Solution:
- Refresh the web browser
- Check browser console for JavaScript errors (F12)
- Verify WebSocket connection is established
- Check server terminal for error messages

---

Problem: Users not seeing join/leave messages

Solution:
- This is normal behavior if you join after the server starts
- Only active connections see messages broadcasted after they connect

---

## Performance Considerations

Connection Limits

- This implementation is suitable for small to medium deployments
- For thousands of concurrent users, consider:
  - Load balancing across multiple server instances
  - Redis for connection state management
  - Database for message persistence

Message Persistence

Currently, messages are not stored. To add persistence:
- Save messages to database on each broadcast
- Load message history when users join
- Implement pagination for older messages

Scalability

For production use:
- Use a message queue (RabbitMQ, Redis)
- Distribute connections across multiple servers
- Use a database for state management
- Implement authentication and authorization

---

## Technical Details

Asynchronous Programming

Uses Python async/await for:
- Non-blocking WebSocket operations
- Concurrent connection handling
- Efficient message broadcasting

Connection Manager

Dictionary-based room management:
```python
self.active_connections: Dict[str, List[WebSocket]]
```

Each room maintains a list of active WebSocket connections

WebSocket Lifecycle

1. Accept connection
2. Listen for messages
3. Broadcast to room on receive
4. Clean up on disconnect

---

## Future Enhancements

- Message persistence with database
- User authentication and authorization
- Direct messaging between users
- Message history retrieval
- User online status indicators
- Typing indicators
- Emoji and rich text support
- File sharing
- Admin controls and moderation
- Rate limiting
- User profiles

---

## Learning Resources

FastAPI Documentation:
- https://fastapi.tiangolo.com
- WebSocket documentation
- Async/await patterns

WebSockets:
- Understanding WebSocket protocol
- Real-time communication patterns
- Connection management strategies

---

## Support

Questions about the code or WebSocket chat?  
Contact: armandgov27@gmail.com

---

## License

MIT License - Feel free to use, modify, and learn!

---

Built by Armand Govea - 2025