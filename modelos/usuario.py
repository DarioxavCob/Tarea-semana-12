from modelos.libro import Libro

class Usuario:
    """
    Representa a un usuario registrado en la biblioteca.
    """
    def __init__(self, nombre: str, id_usuario: str):
        self._nombre = nombre
        self._id_usuario = id_usuario
        # Requisito técnico: Utilizar una lista para almacenar los libros prestados
        self._libros_prestados = [] 

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def id_usuario(self) -> str:
        return self._id_usuario

    @property
    def libros_prestados(self) -> list:
        return self._libros_prestados

    def agregar_libro(self, libro: Libro):
        """Añade un libro a la lista de préstamos del usuario."""
        self._libros_prestados.append(libro)

    def remover_libro(self, isbn: str) -> bool:
        """Busca y elimina un libro de la lista por su ISBN al devolverlo."""
        for libro in self._libros_prestados:
            if libro.isbn == isbn:
                self._libros_prestados.remove(libro)
                return True
        return False

    def __str__(self) -> str:
        return f"Usuario: {self.nombre} (ID: {self.id_usuario}) - Libros prestados: {len(self._libros_prestados)}"