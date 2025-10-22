#POR APRENDER
#Listas
#funciones
#menus 
#exepciones




#Listas permite agregar y eliminar elementos


tareas = []

#contador incremental para asignar ids
nextId = 1

def menu():
    print("TASK LIST \n")
    print("1.agregar tarea")
    print("2.listar tarea")
    print("3.marcar tarea realizada")
    print("4.Eliminar tarea")
    print("5.salir \n")
    
    
#LISTAR TAREAS
def list():
    if not tareas:
        print("no hay tareas")
        return 
    print("\n ID | ESTADO | TITULO")
    
    #[[id,titulo,estado], [id,titulo,estado]] => t representa cada posicion de cada tarea,  no es la posicion global del array i seria 0 y 1 no mas
    for t in tareas:
        estado = "OK" if t[2] else "NOT"
        #Imprime el id el estado y titulo
        print(f"{t[0]:<3} | {estado} | {t[1]}")
 
#AGREGAR TAREA       
#le ponemos global para poder acceder a la variable nextId de forma global        
def agregar():
    global nextId
    titulo = input("Titulo: ".strip())
    if not titulo:
        print("Titulo vacio")
        return
    tareas.append([nextId,titulo,False])
    nextId+=1
    print("Tarea agregada")
    
    
#MARCAR TAREA
def marcarTarea():
    if not tareas:
        print("No hay tareas")
        return
    try:
        tid = int(input("Id de la tarea a marcar como realizada").strip())
    except ValueError:
        print("Id inválido, digite valores numéricos")
        return
    
    for t in tareas:
        if t[0] == tid:
            t[2] = True
            print("Tarea realizada")
            return
    print("No existe el id")
    
    
#ELIMINAR
def eliminar():
    if not tareas:
        print("No hay tareas")
        return
    try:
        tid = int(input("Id de la tarea que se desea eliminar").strip())
    except ValueError:
        print("Id inválido, digite valores numéricos")
        return
    
    for i, t in enumerate(tareas):
        if t[0] == tid:
            del tareas[i]
            print("Tarea eliminada")
            return
    print("No existe el id a eliminar")       
    
    
    
while(True):
    menu()
    op = input("digita la opcion \n").strip()
    if op == "1":
        agregar()
    elif op == "2":
        list()
    elif op == "3":
        marcarTarea()
    elif op == "4":
        eliminar()
    elif op == "5":
        print("Hasta la proxima...")
        break
    else: 
        print("Opción inválida")
        
        
    