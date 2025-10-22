from fastapi import APIRouter, HTTPException
from Services.posts_service import PostsService
from datetime import datetime

router = APIRouter(prefix="/posts", tags=["posts"])
posts_service = PostsService()

@router.post("")
async def crear_post(usuario_id: int, data: dict):
    return posts_service.crear_post(usuario_id, data)

@router.get("")
async def obtener_posts_usuario(usuario: int = None):
    if usuario:
        return posts_service.posts_usuario(usuario)
    raise HTTPException(status_code=400, detail="Debe especificar un usuario")

@router.get("/{id}")
async def obtener_post(id: int):
    return posts_service.obtener_post(id)

@router.post("/{id}/like")
async def dar_like(id: int, usuario_id: int):
    return posts_service.dar_like(id, usuario_id)

@router.get("/{id}/likes")
async def obtener_likes(id: int):
    post = posts_service.obtener_post(id)
    return post.likes

@router.post("/{id}/comentarios")
async def agregar_comentario(id: int, usuario_id: int, texto: str):
    return posts_service.agregar_comentario(id, usuario_id, texto)

@router.get("/{id}/comentarios")
async def obtener_comentarios(id: int):
    post = posts_service.obtener_post(id)
    return post.comentarios

# Rutas para estadísticas
@router.get("/stats/mas-likeado")
async def post_mas_likeado(fecha: str):
    return posts_service.post_mas_likeado(datetime.fromisoformat(fecha))

@router.get("/stats/mas-comentado")
async def post_mas_comentado(fecha: str):
    return posts_service.post_mas_comentado(datetime.fromisoformat(fecha))

@router.get("/stats/por-comentarios")
async def posts_por_comentarios(minimo: int):
    return posts_service.posts_muchos_comentarios(minimo)

@router.get("/stats/por-likes")
async def posts_por_likes(minimo: int):
    return posts_service.posts_muchos_likes(minimo)
