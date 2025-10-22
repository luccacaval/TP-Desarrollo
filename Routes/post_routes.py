from Services.users_service import UsersService
from fastapi import APIRouter, status, Request
from repositories.users_repository import UsersRepository

_userServices = UsersService()
router = APIRouter()
_repo = UsersRepository()

@router.post("/:id")
async def agregarPost(request: Request,id : int):
    data = await request.json()
    return _repo.agregarPost(id, data)

@router.get("/:jijo")
async def obtenerPost(request: Request, jijo: int):
    return _repo.obtenerPost(jijo)

@router.get("/")
async def obtenerPostsPorUsuario(usuario):
    if usuario is not None:
        _repo.obtenerPostsPorUsuario(usuario)

@router.get("/usuarios-activos")
async def obtenerUsuariosActivos():
    return _repo.obtenerUsuariosActivos()

@router.get("/usuarios-inactivos")
async def obtenerUsuariosInactivos():
    return _repo.obtenerUsuariosInactivos()