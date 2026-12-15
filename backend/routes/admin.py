import json,time
from fastapi import APIRouter, Depends, HTTPException
from backend.database import *
from backend.routes.products import products
from backend.routes.orders import orders
from backend.routes.customers import alerts, items
router=APIRouter()
@router.get('/api/dashboard')
def dashboard(u=Depends(user)):
 if u['role']=='admin': return {'users':db('SELECT id,email,role FROM users'),'orders':db('SELECT * FROM orders'),'products':products()}
 if u['role']=='seller': return {'products':db('SELECT * FROM products WHERE seller=:s',s=u['id'])}
 return {'orders':orders(u),'alerts':alerts(u),'items':items(u)}

