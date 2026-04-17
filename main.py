
import todo_manager as t
import storage as s
def main():
    """main interactive interface"""
    while True:
        keuze=int(input("geef je keuze 1add  2see 3mark done 0 om te stoppen "))
        match keuze:
            case 1:
                while True:
                    taak=input("geef je taak")
                    bescrhijving=input("geef je beschrijving")
                    t.add_todo(taak,bescrhijving)
                    invoer=input("wil je stoppen? y/n")
                    if invoer=="j":break
            case 2:
                t.list_todos(s.load_todos())
            case 3:
                data=s.load_todos()
                t.list_todos(data)
                while True:
                    try:
                        indextodo=int(input("geef de index van je todo"))-1
                        if indextodo>len(data)-1:
                            raise ValueError
                    except ValueError:
                        print("verkeerde input")
                    else:
                        break
                t.mark_done(data,indextodo)
                t.list_todos(s.load_todos())
            case 0:
                break
        t.stop()
                




main()
