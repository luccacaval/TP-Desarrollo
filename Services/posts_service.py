from datetime import datetime, timedelta
from fastapi import HTTPException
from repositories.posts_repository import PostsRepository
from entities.post import Post

class PostsService:
    def __init__(self):
        self._repo = PostsRepository()

    def crear_post(self, usuario_id: int, data: dict):
        posts_hoy = self._repo.posts_del_dia(usuario_id, datetime.now())
        if posts_hoy >= 5:
            raise HTTPException(status_code=400, detail="Límite de 5 posts diarios alcanzado")

        post = Post(
            id=self._repo.next_id(),
            titulo=data["titulo"],
            cuerpo=data["cuerpo"],
            idAutor=usuario_id
        )
        return self._repo.guardar(post)

    def obtener_post(self, id: int):
        post = self._repo.obtener(id)
        if not post:
            raise HTTPException(status_code=404, detail="Post no encontrado")
        return post

    def dar_like(self, post_id: int, usuario_id: int):
        post = self.obtener_post(post_id)
        return post.agregar_like(usuario_id)

    def agregar_comentario(self, post_id: int, usuario_id: int, texto: str):
        post = self.obtener_post(post_id)
        return post.agregar_comentario(usuario_id, texto)

    def posts_usuario(self, usuario_id: int):
        return self._repo.listar_posts_usuario(usuario_id)

    def usuarios_activos(self, fecha: datetime):
        usuarios = {}
        for post in self._repo._posts.values():
            if post.fecha.date() == fecha.date():
                usuarios[post.idAutor] = usuarios.get(post.idAutor, 0) + 1
        return [uid for uid, count in usuarios.items() if count > 3]  # 60% de 5 posts = 3

    def usuarios_poco_activos(self):
        fecha_limite = datetime.now() - timedelta(weeks=4)
        usuarios_posts = {}
        for post in self._repo._posts.values():
            if post.fecha >= fecha_limite:
                usuarios_posts[post.idAutor] = usuarios_posts.get(post.idAutor, 0) + 1
        return [uid for uid, count in usuarios_posts.items() if count <= 4]  # 1 post por semana x 4 semanas

    def post_mas_likeado(self, fecha: datetime):
        posts_dia = [post for post in self._repo._posts.values() if post.fecha.date() == fecha.date()]
        if not posts_dia:
            return None
        return max(posts_dia, key=lambda p: len(p.likes))

    def post_mas_comentado(self, fecha: datetime):
        posts_dia = [post for post in self._repo._posts.values() if post.fecha.date() == fecha.date()]
        if not posts_dia:
            return None
        return max(posts_dia, key=lambda p: len(p.comentarios))

    def posts_muchos_comentarios(self, minimo: int):
        return [post for post in self._repo._posts.values() if len(post.comentarios) > minimo]

    def posts_muchos_likes(self, minimo: int):
        return [post for post in self._repo._posts.values() if len(post.likes) > minimo]
