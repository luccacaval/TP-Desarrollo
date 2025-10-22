from datetime import datetime

class Post:
    def __init__(self, id: int, titulo: str, cuerpo: str, idAutor: int):
        if len(cuerpo) > 3000:
            raise ValueError("El cuerpo no puede exceder 3000 caracteres")
            
        self.id = id
        self.titulo = titulo
        self.cuerpo = cuerpo
        self.likes = []
        self.comentarios = []
        self.idAutor = idAutor
        self.fecha = datetime.now()

    def agregar_like(self, userId: int) -> bool:
        if userId not in self.likes:
            self.likes.append(userId)
            return True
        return False

    def agregar_comentario(self, userId: int, texto: str) -> bool:
        if len(texto) > 1000:
            raise ValueError("El comentario no puede exceder 1000 caracteres")
        self.comentarios.append((userId, texto, datetime.now()))
        return True