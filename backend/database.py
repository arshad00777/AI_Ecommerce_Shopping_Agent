import os, secrets
from fastapi import HTTPException, Header
from sqlalchemy import create_engine, text
from pwdlib import PasswordHash
import jwt
url=os.getenv('DATABASE_URL','sqlite:///shop.db').replace('postgres://','postgresql+psycopg://').replace('postgresql://','postgresql+psycopg://')
engine=create_engine(url)
secret=os.getenv('JWT_SECRET','local-demo-only-change-this')
if os.getenv('VERCEL') and (not os.getenv('DATABASE_URL') or not os.getenv('JWT_SECRET')): raise RuntimeError('Configure DATABASE_URL and JWT_SECRET')
ph=PasswordHash.recommended()
def db(sql, **params):
 with engine.begin() as c:
  r=c.execute(text(sql),params)
  return [dict(x) for x in r.mappings()] if r.returns_rows else []
def init():
 for table in ['users (id TEXT PRIMARY KEY,email TEXT UNIQUE,password TEXT,role TEXT)','products (id TEXT PRIMARY KEY,seller TEXT,name TEXT,category TEXT,price INTEGER,stock INTEGER,description TEXT)','items (id TEXT PRIMARY KEY,uid TEXT,pid TEXT,kind TEXT,qty INTEGER)','orders (id TEXT PRIMARY KEY,uid TEXT,total INTEGER,status TEXT,details TEXT)','alerts (id TEXT PRIMARY KEY,uid TEXT,pid TEXT,target INTEGER)','reviews (id TEXT PRIMARY KEY,uid TEXT,pid TEXT,rating INTEGER,comment TEXT)']:
  db('CREATE TABLE IF NOT EXISTS '+table)
 for i,(n,c,p) in enumerate([('Coding Laptop 16GB','Laptop',54999),('Budget Laptop 8GB','Laptop',32999),('Android Phone','Mobile',14999),('Wireless Headphones','Audio',2499),('Running Shoes','Fashion',1999),('Mechanical Keyboard','Accessories',3499)]):
  db('INSERT INTO products VALUES (:id,:s,:n,:c,:p,20,:d) ON CONFLICT (id) DO NOTHING',id=str(i+1),s='demo',n=n,c=c,p=p,d=n+' demo catalog product')
 if os.getenv('ADMIN_EMAIL') and os.getenv('ADMIN_PASSWORD'):
  db('INSERT INTO users VALUES (:id,:e,:p,\'admin\') ON CONFLICT (email) DO NOTHING',id='admin',e=os.environ['ADMIN_EMAIL'].lower(),p=ph.hash(os.environ['ADMIN_PASSWORD']))
init()
def uid(): return secrets.token_hex(12)
def user(authorization:str=Header(default='')):
 try:
  claims=jwt.decode(authorization.removeprefix('Bearer '),secret,algorithms=['HS256']); return db('SELECT id,email,role FROM users WHERE id=:id',id=claims['sub'])[0]
 except Exception: raise HTTPException(401,'Please sign in')
def role(u,*roles):
 if u['role'] not in roles: raise HTTPException(403,'Access denied')
