from fastapi import FastAPI
from pydantic import BaseModel
from agent.agentic_workflow import GraphGuilder
from fastapi.responses import JSONResponse
import os

app = FastAPI()

class QueryRequest(BaseModel):
    query: str

@app.post("/query")
def query_endpoint(query: QueryRequest):
    print(query.query)
    try:
        graph_builder = GraphGuilder(model_provider="groq")
        graph = graph_builder()

        png_graph = graph.get_graph().draw_mermaid_png()
        with open("my_graph.png", "wb") as f:
            f.write(png_graph)

        print(f"Graph generated and saved as 'my_graph.png' in the current directory: {os.getcwd()}")
        messages = {"messages": [query.query]}
        response = graph.invoke(messages)

        if isinstance(response, dict) and "messages" in response:
            return JSONResponse(content={"response": response["messages"][-1].content})
        else: 
            return {"response": str(response)}
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)