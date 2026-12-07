from fastapi import FastAPI, Request, Response
from request_handler import request_handler
app = FastAPI()




@app.post('/llm/api')
async def classify(req: Request,res:Response):
    return await request_handler(req,res)
   
    
