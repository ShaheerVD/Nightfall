
# backend/game_state.py
# This module defines the GameState class to manage the state of the game.
class GameState:
    def __init__(self):
        self.phase="day"    #current phase day or night, voting,execution
        self.room="dorm"    #current room
        self.npc_alive=True;  #if npc is alive or not
        self.npc_name="Ayaka"  #NPC name
        self.clues=[]     #stored clues
        self.history=[]   #conversation log
        
    def add_history(self, msg):
        self.history.append(msg)    


#game state for mvp
game_state = GameState()        