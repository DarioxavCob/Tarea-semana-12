from modelos.libro import Libro
from modelos.usuario import Usuario

class BibliotecaServicio:
    """
    Gestiona la lógica central del sistema: inventario, usuarios y transacciones.
    """
    def __init__(self):
        # Requisito técnico: Diccionario para libros (Clave: ISBN, Valor: Objeto Libro)
        self._libros_disponibles = {} 
        # Requisito técnico: Conjunto (set) para gestionar IDs únicos
        self._ids_usuarios = set()
        # Diccionario auxiliar para acceder rápidamente al objeto Usuario por su ID
        self._usuarios_registrados = {} 

    # --- GESTIÓN DE LIBROS ---

    def añadir_libro(self, libro: Libro) -> bool:
        if libro.isbn in self._libros_disponibles:
            return False # El libro ya existe
        self._libros_disponibles[libro.isbn] = libro
        return True

    def quitar_libro(self, isbn: str) -> bool:
        if isbn in self._libros_disponibles:
            del self._libros_disponibles[isbn]
            return True
        return False

    def buscar_libros(self, criterio: str, valor: str) -> list:
        """
        Busca libros disponibles iterando sobre el diccionario de inventario.
        Criterios válidos: 'titulo', 'autor', 'categoria'
        """
        resultados = []
        valor = valor.lower()
        for libro in self._libros_disponibles.values():
            if criterio == "titulo" and valor in libro.titulo.lower():
                resultados.append(libro)
            elif criterio == "autor" and valor in libro.autor.lower():
                resultados.append(libro)
            elif criterio == "categoria" and valor in libro.categoria.lower():
                resultados.append(libro)
        return resultados

    # --- GESTIÓN DE USUARIOS ---

    def registrar_usuario(self, usuario: Usuario) -> bool:
        if usuario.id_usuario in self._ids_usuarios:
            return False # ID ya registrado
        self._ids_usuarios.add(usuario.id_usuario)
        self._usuarios_registrados[usuario.id_usuario] = usuario
        return True

    def dar_de_baja_usuario(self, id_usuario: str) -> bool:
        if id_usuario in self._ids_usuarios:
            usuario = self._usuarios_registrados[id_usuario]
            # Solo dar de baja si no tiene libros pendientes
            if len(usuario.libros_prestados) > 0:
                raise ValueError("El usuario tiene libros pendientes por devolver.")
            self._ids_usuarios.remove(id_usuario)
            del self._usuarios_registrados[id_usuario]
            return True
        return False

    # --- PRÉSTAMOS Y DEVOLUCIONES ---

    def prestar_libro(self, id_usuario: str, isbn: str) -> bool:
        if id_usuario not in self._ids_usuarios or isbn not in self._libros_disponibles:
            return False
        
        usuario = self._usuarios_registrados[id_usuario]
        libro = self._libros_disponibles.pop(isbn) # Lo saca de disponibles
        usuario.agregar_libro(libro)
        return True

    def devolver_libro(self, id_usuario: str, isbn: str) -> bool:
        if id_usuario not in self._ids_usuarios:
            return False
            
        usuario = self._usuarios_registrados[id_usuario]
        # Buscar el libro en la lista del usuario
        libro_a_devolver = next((l for l in usuario.libros_prestados if l.isbn == isbn), None)
        
        if libro_a_devolver:
            usuario.remover_libro(isbn)
            self._libros_disponibles[isbn] = libro_a_devolver # Regresa a disponibles
            return True
        return False

    def listar_libros_prestados(self, id_usuario: str) -> list:
        if id_usuario in self._usuarios_registrados:
            return self._usuarios_registrados[id_usuario].libros_prestados
        return []