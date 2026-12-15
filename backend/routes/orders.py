import json,time
from fastapi import APIRouter, Depends, HTTPException
from backend.database import *
router=APIRouter()
@router.post('/api/orders')
def checkout(d:dict,u=Depends(user)):
 if d.get('confirm') is not True: raise HTTPException(400,'Confirmation required')
 with engine.begin() as c:
  rows=[dict(r) for r in c.execute(text("SELECT items.pid, SUM(items.qty) AS qty, products.price,products.name FROM items JOIN products ON items.pid=products.id WHERE uid=:u AND kind='cart' GROUP BY items.pid,products.price,products.name"),{'u':u['id']}).mappings()]
  if not rows: raise HTTPException(400,'Empty cart')
  for r in rows:
   if c.execute(text('UPDATE products SET stock=stock-:q WHERE id=:p AND stock>=:q'),{'q':r['qty'],'p':r['pid']}).rowcount!=1: raise HTTPException(409,'Insufficient stock')
  total=sum(r['qty']*r['price'] for r in rows); oid=uid()
  c.execute(text('INSERT INTO orders VALUES (:id,:u,:t,:s,:d)'),{'id':oid,'u':u['id'],'t':total,'s':'Demo paid','d':json.dumps(rows)})
  c.execute(text("DELETE FROM items WHERE uid=:u AND kind='cart'"),{'u':u['id']})
 return {'id':oid,'total':total,'status':'Demo paid — no money charged'}
@router.get('/api/orders')
def orders(u=Depends(user)): return db('SELECT * FROM orders WHERE uid=:u',u=u['id'])
