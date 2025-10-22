from datetime import datetime
from entities.post import Post

class PostsRepository:
    def __init__(self):
        self._posts = {}
        self._current_id = 1

    def next_id(self):
        next_id = self._current_id
        self._current_id += 1
        return next_id

    def guardar(self, post: Post):
        self._posts[post.id] = post
        return post

    def obtener(self, id: int) -> Post:
        return self._posts.get(id)

    def listar_posts_usuario(self, usuario_id: int):
        return [post for post in self._posts.values() if post.idAutor == usuario_id]

    def posts_del_dia(self, usuario_id: int, fecha: datetime):
        return len([
            post for post in self._posts.values() 
            if post.idAutor == usuario_id and post.fecha.date() == fecha.date()
        ])
