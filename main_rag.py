from menus.menu_rag import MenuRag

def main():
    menu = MenuRag(object)  # Aquí deberías pasar la instancia de tu clase RAG

    while True:
        menu.display()
        choice = input("Elige una opción (0-6): ")
        if choice == "0":
            print("Saliendo del programa.")
            break
        menu.handle_choice(choice)

if __name__ == "__main__":
    main()