import json,time
from fastapi import APIRouter, Depends, HTTPException
from backend.database import *
router=APIRouter()
@router.post('/api/register')
def register(d:dict):
 e=str(d.get('email','')).lower().strip(); p=str(d.get('password','')); r=d.get('role','customer')
 if '@' not in e or len(p)<8 or r not in ['customer','seller']: raise HTTPException(400,'Valid email and 8 character password required')
 if db('SELECT id FROM users WHERE email=:e',e=e): raise HTTPException(409,'Email exists')
 db('INSERT INTO users VALUES (:id,:e,:p,:r)',id=uid(),e=e,p=ph.hash(p),r=r); return {'ok':True}
@router.post('/api/login')
def login(d:dict):
 rows=db('SELECT * FROM users WHERE email=:e',e=str(d.get('email','')).lower().strip())
 if not rows or not ph.verify(str(d.get('password','')),rows[0]['password']): raise HTTPException(401,'Invalid credentials')
 u=rows[0]; return {'token':jwt.encode({'sub':u['id'],'exp':int(time.time())+86400},secret,algorithm='HS256'),'role':u['role']}
