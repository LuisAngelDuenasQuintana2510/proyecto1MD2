def Saludo(nombre: str) -> str:
    return f"hola, {nombre}! Bienvenido a Git Commit exitoso."

if  __name__ == "__main__":
    nombre = input("¿Tu nombre?")
    print(Saludo(nombre))
    print("editar desde GitHub")
