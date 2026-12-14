from fastapi import FastAPI,APIRouter 
router= APIRouter ()

@router.get("/auth")
def authencation():
    return {'user' : 'authencated'}