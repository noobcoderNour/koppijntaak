import json
def load_todos():
    """loads the json bestand if exists"""
    try:
        with open("storage.json","r",encoding='utf-8') as f:
            data=json.load(f)
    except FileNotFoundError:
        print("file bestaat nog niet")
        return []
    except json.JSONDecodeError:
        print("file is leeg")
        return []
    else:
        return data
def save_todos(todo,overwrite=True):
    """saves updated todo"""
    data=load_todos()
    data.append(todo)
    if not overwrite:
        data=todo
    else:
        data=load_todos()
        data.append(todo)
    try:
        with open("storage.json","w",encoding='utf-8') as f:
            json.dump(data,f,indent=4)
    except Exception as e:
        print(e)