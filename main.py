from modelos.libro import Libro
from modelos.usuario import Usuario
from servicios.biblioteca_servicio import BibliotecaServicio

def mostrar_menu():
    print("\n" + "="*40)
    print("SISTEMA DE GESTIÓN DE BIBLIOTECA")
    print("="*40)
    print("1. Añadir un libro")
    print("2. Quitar un libro")
    print("3. Registrar un usuario")
    print("4. Dar de baja a un usuario")
    print("5. Prestar un libro")
    print("6. Devolver un libro")
    print("7. Buscar libros")
    print("8. Listar libros prestados de un usuario")
    print("9. Salir")
    print("="*40)

def main():
    servicio = BibliotecaServicio()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == '1':
                titulo = input("Título: ")
                autor = input("Autor: ")
                categoria = input("Categoría: ")
                isbn = input("ISBN: ")
                libro = Libro(titulo, autor, categoria, isbn)
                if servicio.añadir_libro(libro):
                    print("✅ Libro añadido con éxito.")
                else:
                    print("❌ Error: Ya existe un libro con ese ISBN.")

            elif opcion == '2':
                isbn = input("ISBN del libro a quitar: ")
                if servicio.quitar_libro(isbn):
                    print("✅ Libro eliminado del inventario.")
                else:
                    print("❌ Error: Libro no encontrado en el inventario.")

            elif opcion == '3':
                nombre = input("Nombre del usuario: ")
                id_usuario = input("ID de usuario: ")
                usuario = Usuario(nombre, id_usuario)
                if servicio.registrar_usuario(usuario):
                    print("✅ Usuario registrado con éxito.")
                else:
                    print("❌ Error: El ID de usuario ya está registrado.")

            elif opcion == '4':
                id_usuario = input("ID de usuario a dar de baja: ")
                try:
                    if servicio.dar_de_baja_usuario(id_usuario):
                        print("✅ Usuario dado de baja con éxito.")
                    else:
                        print("❌ Error: Usuario no encontrado.")
                except ValueError as e:
                    print(f"❌ Error: {e}")

            elif opcion == '5':
                id_usuario = input("ID de usuario: ")
                isbn = input("ISBN del libro a prestar: ")
                if servicio.prestar_libro(id_usuario, isbn):
                    print("✅ Libro prestado con éxito.")
                else:
                    print("❌ Error: Usuario no encontrado o libro no disponible.")

            elif opcion == '6':
                id_usuario = input("ID de usuario: ")
                isbn = input("ISBN del libro a devolver: ")
                if servicio.devolver_libro(id_usuario, isbn):
                    print("✅ Libro devuelto con éxito.")
                else:
                    print("❌ Error: No se pudo procesar la devolución. Verifique los datos.")

            elif opcion == '7':
                criterio = input("Criterio de búsqueda (titulo, autor, categoria): ").lower()
                if criterio in ['titulo', 'autor', 'categoria']:
                    valor = input(f"Ingrese el valor para '{criterio}': ")
                    resultados = servicio.buscar_libros(criterio, valor)
                    if resultados:
                        print(f"\nResultados ({len(resultados)}):")
                        for lib in resultados:
                            print(f"- {lib}")
                    else:
                        print("ℹ️ No se encontraron libros.")
                else:
                    print("❌ Criterio inválido.")

            elif opcion == '8':
                id_usuario = input("ID de usuario: ")
                prestados = servicio.listar_libros_prestados(id_usuario)
                if prestados:
                    print(f"\nLibros prestados al usuario {id_usuario}:")
                    for lib in prestados:
                        print(f"- {lib.titulo} ({lib.isbn})")
                else:
                    print("ℹ️ El usuario no tiene libros prestados o no existe.")

            elif opcion == '9':
                print("Saliendo del sistema...")
                break

            else:
                print("❌ Opción no válida. Intente de nuevo.")

        except Exception as e:
            print(f"❌ Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    main()