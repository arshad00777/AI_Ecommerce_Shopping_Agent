from rag.retriever import retrieve
from ai_agents.agent import recommend
def graph_chat(query, products):
    from typing import TypedDict
    from langgraph.graph import StateGraph, START, END
    from langchain_core.runnables import RunnableLambda
    class State(TypedDict):
        query:str
        catalog:list
        result:dict
    def search(s): return {'catalog':retrieve(s['query'],s['catalog'])}
    def respond(s): return {'result':RunnableLambda(lambda x:recommend(x['query'],x['catalog'])).invoke(s)}
    g=StateGraph(State); g.add_node('retrieve',search); g.add_node('recommend',respond); g.add_edge(START,'retrieve'); g.add_edge('retrieve','recommend'); g.add_edge('recommend',END)
    result=g.compile().invoke({'query':query,'catalog':products,'result':{}})['result']; result['mode']='LangGraph + LangChain + FAISS'; return result

