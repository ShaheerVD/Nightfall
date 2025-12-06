# Nightfall - AI-Powered Social Deduction Game

A text-based social deduction game prototype inspired by **Werewolf**, **Gnosia**, and **Among Us**, powered by Large Language Models to create dynamic, emergent gameplay with complete player freedom.

## 🎮 Concept

Wolf is a social deduction mystery game where players interact with AI-driven NPCs in a tense, atmospheric environment. Unlike traditional games with scripted responses, the LLM provides:

- **Complete player freedom** - Say or do anything, and the game adapts
- **Dynamic NPC responses** - Characters react naturally to player actions and words
- **Persistent memory** - All events, conversations, and discoveries influence future NPC behavior
- **Intelligent decision-making** - NPCs remember everything when voting during execution phases and deciding night targets

## 🏗️ Current Status

**Prototype/MVP Stage** - Core mechanics are being developed and tested.

### Working Features

- FastAPI backend server
- LLM integration via Ollama (local inference)
- Basic game state management
- Player input processing
- NPC narrator responses
- Conversation history tracking
- Phase system (day/night/voting/execution)
- Room-based navigation
- Clue collection system

## 🛠️ Technology Stack

**Backend:**

- Python 3.x
- FastAPI - Web framework
- Pydantic - Data validation
- Ollama - Local LLM inference (currently using llama3.2:3b)

**Frontend:**

- _(In development)_

## 📋 Prerequisites

1. **Python 3.8+** installed
2. **Ollama** installed and running locally
   - Download from: https://ollama.com
   - Pull the model: `ollama pull llama3.2:3b`
   - Ensure Ollama is running on `http://localhost:11434`

## 🚀 Installation & Setup

1. Clone the repository:

```bash
git clone <repository-url>
cd Wolf
```

2. Install Python dependencies:

```bash
pip install fastapi uvicorn pydantic requests
```

3. Start the Ollama service (if not already running):

```bash
ollama serve
```

4. Run the backend server:

```bash
cd backend
uvicorn main:app --reload
```

5. The API will be available at `http://localhost:8000`

## 📡 API Endpoints

### `POST /turn`

Process player input and receive NPC/narrator response.

**Request:**

```json
{
  "text": "I want to search the room for clues"
}
```

**Response:**

```json
{
  "response": "The dim light reveals something glinting under the bed...",
  "phase": "day",
  "room": "dorm"
}
```

### `GET /reset`

Reset the game state to initial conditions (for testing).

**Response:**

```json
{
  "status": "reset"
}
```

## 🎯 Game Mechanics (Planned)

### Core Loop

1. **Day Phase** - Players investigate, talk to NPCs, gather clues
2. **Discussion Phase** - Players and NPCs share information and suspicions
3. **Voting Phase** - Democratic vote to eliminate a suspect
4. **Execution Phase** - Consequences of the vote
5. **Night Phase** - Werewolves select their target
6. Repeat until victory or defeat

### AI Memory System

The LLM maintains context of:

- All player statements and actions
- NPC observations and interactions
- Discovered clues and their locations
- Previous votes and eliminations
- Suspicious behavior patterns
- Alliance formations

This persistent memory ensures NPCs make informed decisions during critical game moments.

## 🧠 LLM Integration

The game uses a narrator-style LLM that:

- Maintains a suspenseful, atmospheric tone
- Responds dynamically to any player input
- Tracks game state (NPCs alive/dead, current room, phase, clues)
- Provides concise, immersive responses (3-5 sentences)
- Never breaks character or game immersion

### Customization

Change the LLM model in `backend/llm_client.py`:

```python
llm = LLMClient(model="llama3.2:3b")  # Change model here
```

## 📁 Project Structure

```
Wolf/
├── backend/
│   ├── main.py          # FastAPI application & endpoints
│   ├── game_state.py    # Game state management
│   └── llm_client.py    # Ollama LLM integration
├── frontend/            # (In development)
└── README.md
```

## 🔮 Roadmap

### Short-term Goals

- [ ] Implement multiple NPCs with distinct personalities
- [ ] Add voting system mechanics
- [ ] Develop night phase werewolf actions
- [ ] Create frontend UI for better UX
- [ ] Expand room system and navigation
- [ ] Implement win/lose conditions

### Long-term Vision

- [ ] Enhanced memory system with vector embeddings
- [ ] Character relationship dynamics
- [ ] Procedurally generated scenarios
- [ ] Multiple game modes and scenarios
- [ ] Voice integration for immersive experience
- [ ] Multiplayer support (humans + AI NPCs)

## 🤝 Contributing

This is a prototype project. Contributions, ideas, and feedback are welcome!

## 🙏 Acknowledgments

Inspired by:

- **Werewolf/Mafia** - The classic social deduction game
- **Gnosia** - For its engaging single-player social deduction mechanics
- **Among Us** - For making social deduction games mainstream

---

**Note:** This is an experimental prototype exploring the intersection of LLMs and game design. The AI-driven approach allows for unprecedented player freedom and emergent storytelling in the social deduction genre.
