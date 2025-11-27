def move_on_rails(position, moves):
    try:
        for move in moves:
            if move == "L":
                position -= 1
            elif move == "R":
                position += 1
            elif move == "D":
                position -= 3
            else:
                move = int(move)
                position = move
                
            if position <= 0:
                position = 0              
    except ValueError:
        return "Error: bad move"
    except Exception:
        return "Error: other"
        
    return position

def test_rails():
    a = move_on_rails(10, ["L", "R", "5", "D"])
    if a == 2:
        print("pass")
    else:
        print("fail")

    b = move_on_rails(10, ["L", "XXX", "5", "D"])
    if b == 2:
        print("pass")
    else:
        print("fail")

test_rails()