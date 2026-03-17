def mem_process(inp):
    request1 = inp
    x = open("Memory.txt", "r")
    file=open("Memory.txt",'a')
    y = x.readlines()
    key = []
    for i in y:
        if request1 in i:
            final = i.split("|")
            key.extend(final)
            break
    if key==[]:
        key.append("Sorry can't Understand")

    for i in key:
        if request1 in key:
            res = key[-1]
            #talk(res)
            print("Jarvis:"+res)
        else:
            out = "Sorry I can't understand what you are saying."
            print("Jarvis:"+out)
            answer="y"
            q=[]
            a=[]
            while answer == "y":
                print("If you allow me i can learn that\n")
                answer=input("enter your request: ")
                if answer == "y":
                    print("Enter the question\n")
                    question= input(">>>")
                    q.append(question)
                    while True:
                        print("Is there any other question??")
                        y=input("enter y or n")
                        while y=="y":
                            print("Enter the question\n")
                            question= input(">>>")
                            q.append(question)
                            print("Is there any other question??")
                            y=input("enter y or n")
                        break
                    print("Enter my response\n")
                    answer_q=input('>>>')
                    a.append(answer_q)
                    while True:
                        print("Is there any other answer??")
                        y=input("enter y or n")
                        while y=="y":
                            print("Enter the answer\n")
                            answer_q= input(">>>")
                            a.append(answer_q)
                            print("Is there any other answer??")
                            y=input("enter y or n")
                        break
                    q_append=""
                    a_append=""
                    line=""
                    for i in q:
                        q_append+= i+"|"
                    for i in a:
                        a_append+=i+"|"
                    lst=list(a_append)
                    lst.pop(-1)
                    a_append=""
                    for i in lst:
                        a_append+=i
                    line="\n"+q_append+a_append
                    file.write(line)
                    print("Entry updated to memory")
                    file.close()
                break
        key.clear()
while True:
    A=input("You : ")       
    mem_process(A)
