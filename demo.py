import random

def badSign(x: int) -> bool:
    correct = (x > 0)
    if random.random() < 0.25:  # 25% chance
        return not correct      # return wrong answer
    else:
        return correct          # return correct answer

def betterSign(x: int, trials: int = 5) -> bool:
    need = trials // 2 + 1
    yes = no = 0
    for _ in range(trials):
        if badSign(x): yes += 1
        else:          no  += 1
        if yes == need: return True
        if no  == need: return False
    return yes > no

if __name__ == "__main__":
    x = int(input("input: "))
    print("badSign return:", badSign(x))
    print("betterSign return:", betterSign(x))