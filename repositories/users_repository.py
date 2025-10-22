from entities.user import Usuario
from entities.post import Post

class UsersRepository:
    def __init__(self):
        self._usuarios = {}  # Un solo diccionario que almacena usuarios por ID
        self._next_id = 1
        self._posts = []
    

    def next_id(self):
        current_id = self._next_id
        self._next_id += 1
        
        return current_id


    def listar_usuarios(self):
        return list(self._usuarios.values())


    def obtener(self, id_):
        return self._usuarios.get(id_)


    def obtener_por_email(self, email):
        # Buscar en todos los usuarios por email
        for usuario in self._usuarios.values():
            if usuario.email == email:
                return usuario
                
        return None


    def actualizar(self, usuario):
        # Actualizar el usuario en el diccionario
        self._usuarios[usuario.id] = usuario
        return usuario

    def guardar(self, usuario):
        # Guardar el usuario en el diccionario
        self._usuarios[usuario.id] = usuario
        return usuario
    
    def obtenerPost(self, jijo):
        return self._posts.get(jijo)
    
    def agregarPost(self, id,post):
        if (self.obtener(id).posteosEnElDia() < 5):
            nuevoPost = Post(post.titulo, post.cuerpo, post.likes, post.comentarios, id)
            self._posts.append(nuevoPost)
            #titulo : str, cuerpo : str,likes : list[int], comentarios : list[(int,str)], idAutor : int
        
    def obtenerPostsPorUsuario(self, id):
        response = []
        for post in self._posts:
            if post.idAutor == id:
                response.append(post)
        return response

    def obtenerUsuariosActivos(self):
        response = []
        for usuario in self._usuarios:
            if usuario.posteosEnElDia() > 3:
                response.append(usuario)
        return response