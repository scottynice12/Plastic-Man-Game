import random
import os
import time

def clear():
    os.system('cls')

class Fighter:
    def __init__(self, name, stretch=False):
        self.name = name
        self.stretch = stretch
        self.health = 100
        self.max_health = 100
        self.pos = 20
        self.is_blocking = False
        self.stun_timer = 0
        
    def take_damage(self, amount):
        if self.stun_timer > 0:
            return
        if self.is_blocking:
            amount = amount // 2
        self.health -= amount
        self.stun_timer = 5
        if self.health < 0:
            self.health = 0
            
    def update(self):
        if self.stun_timer > 0:
            self.stun_timer -= 1
            
    def punch(self):
        return random.randint(8, 12)
    
    def kick(self):
        return random.randint(10, 15)
    
    def stretch_punch(self):
        if self.stretch:
            return random.randint(15, 20)
        return 0

def draw_battle(p1, p2, action_msg=""):
    clear()
    print("=" * 70)
    print(f"Player 1 - {p1.name}  HP: {p1.health}/{p1.max_health}   |   CPU - {p2.name}  HP: {p2.health}/{p2.max_health}")
    print("=" * 70)
    
    # Create a line of 70 characters
    line = [' '] * 70
    
    # Position markers (P1 left, P2 right)
    p1_idx = max(0, min(68, p1.pos))
    p2_idx = max(0, min(68, 70 - p2.pos))
    
    # Character symbols
    if p1.stun_timer > 0:
        line[p1_idx] = '💢'
    else:
        line[p1_idx] = '👤'
    
    if p2.stun_timer > 0:
        line[p2_idx] = '💢'
    else:
        line[p2_idx] = '👾'
    
    # Show stretch effect if active
    if action_msg and 'STRETCH' in action_msg:
        if 'Plastic' in p1.name or 'Elongated' in p1.name:
            for i in range(p1_idx+1, p2_idx):
                line[i] = '~'
        elif 'Plastic' in p2.name or 'Elongated' in p2.name:
            for i in range(p2_idx+1, p1_idx):
                line[i] = '~'
    
    print(''.join(line))
    print("-" * 70)
    
    # Action message
    print(action_msg)
    print()
    print("Commands: [P]unch  [K]ick  [B]lock  [S]tretch  [M]ove closer  [N]ove away")

def choose_fighter(player_num):
    clear()
    print(f"Player {player_num}, choose your fighter:")
    rosters = [
        ("Plastic Man", True),
        ("Batman", False),
        ("Elongated Man", True),
        ("The Question", False),
        ("Booster Gold", False),
    ]
    for i, (name, stretch) in enumerate(rosters, 1):
        print(f"{i}. {name}")
    while True:
        try:
            choice = int(input("Enter number: "))
            if 1 <= choice <= 5:
                name, stretch = rosters[choice-1]
                return Fighter(name, stretch)
        except:
            pass
        print("Invalid choice")

def game_loop():
    p1 = choose_fighter(1)
    p2 = choose_fighter(2)
    p2.is_ai = True  # mark as AI
    
    turn = 0  # 0 = player, 1 = AI
    action_msg = "FIGHT!"
    
    while p1.health > 0 and p2.health > 0:
        p1.update()
        p2.update()
        
        if turn == 0:  # Player turn
            draw_battle(p1, p2, action_msg)
            cmd = input("> ").strip().lower()
            
            if cmd == 'm':
                p1.pos = min(60, p1.pos + 5)
                action_msg = f"{p1.name} moves closer"
            elif cmd == 'n':
                p1.pos = max(5, p1.pos - 5)
                action_msg = f"{p1.name} moves away"
            elif cmd == 'b':
                p1.is_blocking = True
                action_msg = f"{p1.name} blocks"
            elif cmd == 'p':
                damage = p1.punch()
                if abs(p1.pos - (70 - p2.pos)) < 15:
                    p2.take_damage(damage)
                    action_msg = f"{p1.name} punches for {damage} damage!"
                else:
                    action_msg = "Too far away!"
            elif cmd == 'k':
                damage = p1.kick()
                if abs(p1.pos - (70 - p2.pos)) < 12:
                    p2.take_damage(damage)
                    action_msg = f"{p1.name} kicks for {damage} damage!"
                else:
                    action_msg = "Too far away!"
            elif cmd == 's' and p1.stretch:
                damage = p1.stretch_punch()
                if abs(p1.pos - (70 - p2.pos)) < 30:
                    p2.take_damage(damage)
                    action_msg = f"{p1.name} STRETCHES for {damage} damage!"
                else:
                    action_msg = "Even stretch can't reach!"
            else:
                action_msg = "Invalid command"
                continue
            p1.is_blocking = False
            turn = 1
            
        else:  # AI turn
            draw_battle(p1, p2, action_msg)
            time.sleep(1)
            dist = abs(p1.pos - (70 - p2.pos))
            # Simple AI
            if dist > 20:
                p2.pos = min(60, p2.pos + 4)
                action_msg = f"{p2.name} moves closer"
            elif random.random() < 0.3:
                p2.is_blocking = True
                action_msg = f"{p2.name} blocks"
            else:
                if random.random() < 0.4 and p2.stretch and dist < 30:
                    damage = p2.stretch_punch()
                    p1.take_damage(damage)
                    action_msg = f"{p2.name} STRETCHES for {damage} damage!"
                elif random.random() < 0.5:
                    if dist < 15:
                        damage = p2.punch()
                        p1.take_damage(damage)
                        action_msg = f"{p2.name} punches for {damage} damage!"
                    else:
                        action_msg = f"{p2.name} tries to punch but misses"
                else:
                    if dist < 12:
                        damage = p2.kick()
                        p1.take_damage(damage)
                        action_msg = f"{p2.name} kicks for {damage} damage!"
                    else:
                        action_msg = f"{p2.name} tries to kick but misses"
            p2.is_blocking = False
            turn = 0
            time.sleep(0.8)
    
    clear()
    if p1.health <= 0:
        print(f"{p2.name} WINS!")
    else:
        print(f"{p1.name} WINS!")
    input("\nPress Enter to exit")

if __name__ == "__main__":
    game_loop()
