import json,time
from fastapi import APIRouter, Depends, HTTPException
from backend.database import *
router=APIRouter()
@router.get('/api/items')
def items(u=Depends(user)): return db('SELECT items.*,products.name,products.price FROM items JOIN products ON items.pid=products.id WHERE uid=:u',u=u['id'])
@router.post('/api/items')
def item(d:dict,u=Depends(user)):
 k=d.get('kind','cart'); p=d['pid']; q=int(d.get('qty',1))
 if k not in ['cart','wishlist'] or not 1<=q<=100 or not db('SELECT id FROM products WHERE id=:p',p=p): raise HTTPException(400,'Invalid item')
 db('INSERT INTO items VALUES (:id,:u,:p,:k,:q)',id=uid(),u=u['id'],p=p,k=k,q=q); return {'ok':True}
@router.delete('/api/items/{id}')
def remove(id:str,u=Depends(user)):
 db('DELETE FROM items WHERE id=:id AND uid=:u',id=id,u=u['id']); return {'ok':True}
@router.post('/api/alerts')
def alert(d:dict,u=Depends(user)):
 db('INSERT INTO alerts VALUES (:id,:u,:p,:t)',id=uid(),u=u['id'],p=d['pid'],t=int(d['target'])); return {'ok':True}
@router.get('/api/alerts')
def alerts(u=Depends(user)): return db('SELECT alerts.*,products.name,products.price FROM alerts JOIN products ON alerts.pid=products.id WHERE uid=:u',u=u['id'])
