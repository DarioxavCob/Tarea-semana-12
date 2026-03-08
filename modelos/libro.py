class Libro:
    """
    Representa un libro dentro del sistema de la biblioteca.
    Se aplica encapsulamiento usando atributos protegidos (_atributo) y propiedades.
    """
    def __init__(self, titulo: str, autor: str, categoria: str, isbn: str):
        # Requisito técnico: Título y autor en una tupla (inmutable)
        self._info_basica = (titulo, autor)
        self._categoria = categoria
        self._isbn = isbn

    @property
    def titulo(self) -> str:
        return self._info_basica[0]

    @property
    def autor(self) -> str:
        return self._info_basica[1]

    @property
    def categoria(self) -> str:
        return self._categoria

    @property
    def isbn(self) -> str:
        return self._isbn

    def __str__(self) -> str:
        return f"'{self.titulo}' por {self.autor} (Categoría: {self.categoria}, ISBN: {self.isbn})"