from fastapi import APIRouter, Depends
from backend.database import user, role, db
router=APIRouter()
@router.get("/api/seller/inventory")
def inventory(u=Depends(user)):
 role(u,"seller","admin"); return db("SELECT * FROM products WHERE seller=:s",s=u["id"])
