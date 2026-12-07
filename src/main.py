from fastapi import FastAPI


app = FastAPI()




@app.post('/llm/api')
async def classify()