#main
# This is the main entry point for the backend application.
from fastapi import FastAPI
from pydantic import BaseModel
from game_state import game_state
from llm_client import llm

#initialize fastapi
app = FastAPI()

#pydantic model for player input
class PlayerInput(BaseModel):
    text: str
 #function to build system prompt based on game state   
def build_system_prompt():    
    return f"""
    You are the narrator of a tense Jinrou/Gnosia/Among Us/Werewolf social deduction-style mystery game.

    Facts you must obey:
    - NPC: {game_state.npc_name} is alive = {game_state.npc_alive}
    - Current room: {game_state.room}
    - Current phase: {game_state.phase}
    - Clues found so far: {game_state.clues}

    Tone: Suspenseful, serious, immersive.
    Keep responses concise but atmospheric (3–5 sentences).
    Always react to the player's input.
"""
#endpoint to handle player input and return npc response
@app.post("/turn")
def turn(input:PlayerInput):
    #store history
    game_state.add_history(f"Player: {input.text}")
    
    #build system prompt
    system_prompt=build_system_prompt()
    #get llm response
    npc_response=llm.generate(system_prompt,input.text)
    
    #store history
    game_state.add_history(f"Narrator: {npc_response}")
    
    return {
        "response":npc_response,
        "phase":game_state.phase,
        "room":game_state.room,    
            
            }

#simple reset endpoint for testing
@app.get("/reset")
def reset():
    from game_state import GameState
    game_state.__dict__.update(GameState().__dict__)
    return {"status":"reset"}
        