from dataclasses import dataclass, field


@dataclass
class Player:
  id: int
  location: int = 0


@dataclass
class Game:
  running: bool = True
  current_player_idx: int = 0
  players: tuple[Player, ...] = ()


player = Player(0)

def create_players(num: int = 2) -> tuple[Player]:
  players = []
  for i in range(num):
    players.append(
      Player(id=i)
    )
  return tuple(players)


def announce_player(player: Player):
  name = f"Player {player.id}"
  print(f"It is {name}'s turn.")
  print(f"{name} is at {player.location}.")
  

def advance_player(player: Player):
  name = f"Player {player.id}"
  player.location += 1
  print(f"{name} moved to {player.location}.")


def get_current_player(game: Game) -> Player:
  idx = game.current_player_idx
  return game.players[idx]



def main():
  game = Game()
  game.players = create_players(2)
  
  while game.running:
    current_player = get_current_player(game)
    announce_player(current_player)
    response = input("Command?\n   ")
    
    if response.lower() == "q":
      game.running = False
      continue
  
    if response.lower() == "r":
      advance_player(player)
      continue
      
    print(
      "Command not recognized: "
      f"'{response}'\n")
  
  print("Done.")

  if __name__=="__main__":
    main()
