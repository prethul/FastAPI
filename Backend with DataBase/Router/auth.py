from fastapi import FastAPI,APIRouter 
router= APIRouter ()

@router.post("/createusers")
def authencation():
    return {'user' : 'authencated'}