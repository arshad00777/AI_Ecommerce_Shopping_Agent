import json,time
from fastapi import APIRouter, Depends, HTTPException
from backend.database import *
router=APIRouter()
@router.get('/api/products')
def products(): return db('SELECT * FROM products ORDER BY price')
@router.post('/api/products')
def add_product(d:dict,u=Depends(user)):
 role(u,'seller','admin'); p=int(d['price']); s=int(d['stock'])
 if p<1 or s<0: raise HTTPException(400,'Invalid price or stock')
 db('INSERT INTO products VALUES (:id,:s,:n,:c,:p,:q,:d)',id=uid(),s=u['id'],n=d['name'],c=d['category'],p=p,q=s,d=d.get('description','')); return {'ok':True}
@router.get('/api/compare/{pid}')
def compare(pid:str):
 p=db('SELECT * FROM products WHERE id=:id',id=pid)
 if not p: raise HTTPException(404)
 return [{'store':s,'price':round(p[0]['price']*m),'demo':True} for s,m in [('Our catalog',1),('Demo retailer A',1.05),('Demo retailer B',.97)]]
@router.post('/api/reviews')
def review(d:dict,u=Depends(user)):
 r=int(d['rating']);
 if not 1<=r<=5: raise HTTPException(400,'Invalid rating')
 db('INSERT INTO reviews VALUES (:id,:u,:p,:r,:c)',id=uid(),u=u['id'],p=d['pid'],r=r,c=str(d['comment'])[:2000]); return {'ok':True}
@router.get('/api/reviews/{pid}')
def reviews(pid:str):
 rows=db('SELECT rating,comment FROM reviews WHERE pid=:p',p=pid); return {'reviews':rows,'average':sum(r['rating'] for r in rows)/len(rows) if rows else None,'positive':sum(r['rating']>=4 for r in rows)}
