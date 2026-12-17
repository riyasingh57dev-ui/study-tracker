import csv

tasks = []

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

def save():
    with open("task.csv", "w",newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["topic","minutes"])
        writer.writeheader()
        for task in tasks:
            writer.writerow(task)

def load():
    try:
        with open("task.csv","r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["minutes"] = int(row["minutes"])
                tasks.append(row)
    except FileNotFoundError:
        pass

def main():
    load()
    add_task()
    save()
    for task in tasks:
        print(task["topic"],"-",task["minutes"],"min")
    print(final(),"mins")
main()