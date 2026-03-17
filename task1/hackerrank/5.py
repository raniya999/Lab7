if __name__ == '__main__':
    N = int(input())
    res = []
    
    for _ in range(N):
   
        command = input().split()
        
        cmd_name = command[0]
        
        if cmd_name == "insert":
            res.insert(int(command[1]), int(command[2]))
        elif cmd_name == "print":
            print(res)
        elif cmd_name == "remove":
            res.remove(int(command[1]))
        elif cmd_name == "append":
            res.append(int(command[1]))
        elif cmd_name == "sort":
            res.sort()
        elif cmd_name == "pop":
            res.pop()
        elif cmd_name == "reverse":
            res.reverse()