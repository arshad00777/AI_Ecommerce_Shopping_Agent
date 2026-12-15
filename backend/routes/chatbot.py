import json,time
from fastapi import APIRouter, Depends, HTTPException
from backend.database import *
from backend.routes.products import products
router=APIRouter()
@router.post('/api/ai/chat')
def chat(d:dict): 
 from ai_agents.advanced import graph_chat
 return graph_chat(str(d.get('message',''))[:2000],products())
