def safe_dial(file):
    position = 50
    hits = 0
    
    with open(file, 'r') as f:
        liststuff = f.read().strip().split('\n')
    
    for location in liststuff:
        if not location:
            continue
            
        direction = location[0]
        steps = int(location[1:])
        
        if direction == 'R':
            for i in range(1, steps + 1):
                if (position + i) % 100 == 0:
                    hits += 1
            position = (position + steps) % 100
            
        elif direction == 'L':

            for i in range(1, steps + 1):
                if (position - i) % 100 == 0:
                    hits += 1
            position = (position - steps) % 100
    

    print(f"Answer: {hits}")

if __name__ == "__main__":
    safe_dial('inputs.txt')