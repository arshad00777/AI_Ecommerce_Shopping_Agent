from fastapi import APIRouter, Depends
from backend.database import user, role, db
router=APIRouter()
@router.get("/api/payments/config")
def config():
 import os
 return {"configured":bool(os.getenv("RAZORPAY_KEY_ID")),"mode":"test only"}
