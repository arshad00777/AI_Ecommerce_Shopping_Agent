import os, json, time, secrets
from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, text
from pwdlib import PasswordHash
import jwt
from backend.database import *
app=FastAPI()
app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:5173'],allow_methods=['*'],allow_headers=['*'])

from backend.routes import auth, products, orders, payments, customers, sellers, admin, chatbot
for module in [auth, products, orders, payments, customers, sellers, admin, chatbot]: app.include_router(module.router)
from backend.routes.advanced import install
install(app,db,user,role,uid,products.products,engine)

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "AI E-commerce Shopping Agent Backend is running",
        "version": "1.0.0"
    }