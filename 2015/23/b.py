with open("input.txt", 'r') as f:
    instructions = f.read().splitlines()
registries = {}
registries['a']=1
registries['b']=0

instruction_addr = 0

while(instruction_addr < len(instructions)):
    formated = instructions[instruction_addr].replace(",", "").split()
    instruction = formated[0]
    if(instruction=="hlf"):
        registries[formated[1]]/=2
        instruction_addr+=1
    elif(instruction=="tpl"):
        registries[formated[1]]*=3
        instruction_addr+=1
    elif(instruction=="inc"):
        registries[formated[1]]+=1
        instruction_addr+=1
    elif(instruction=="jmp"):
        instruction_addr+=(int(formated[1]))
    elif(instruction=="jie"):
        if(registries[formated[1]]%2==0):
            instruction_addr+=(int(formated[2]))
        else:
            instruction_addr+=1
    elif(instruction=="jio"):
        if(registries[formated[1]]==1):
            instruction_addr+=(int(formated[2]))
        else:
            instruction_addr+=1
print(registries['b'])