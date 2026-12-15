

tasks = [{"topic":"maths","minutes":30},{"topic":"physics","minutes":20}]

def add():
    topic = input("Topic: ")
    time = int(input("Minutes: "))
    tasks.append({"topic":topic,"minutes":time})

def add_task():
    while True:
        choice = input("Add more task (y/n)?: ").lower()
        if choice=="y":
            add()
        elif choice=="n":
            break
        
def final():
    total = 0
    for task in tasks:
        total = total + task["minutes"]
    return total
        
def main():
    add_task()
    for task in tasks:
        print(task["topic"],"-",task["minutes"],"min")
    print(final(),"mins")
main()