import storage as s
import os

def add_todo(todo,beschrijving):
    """adds to do to the json file"""
    
    data={"todo":todo,"beschrijving":beschrijving,"complete":False}
    s.save_todos(data)

def list_todos(todos,item=False):
    
    for index,item in enumerate(todos,1):
        print(index)
        for key,value in item.items():
            print(value)
        print("\n")
    


def mark_done(todo,index):

    todo[index]["complete"]=True
    s.save_todos(todo,False)

def stop():
    input("Verdergaan? druk op enter")
    os.system("cls")

