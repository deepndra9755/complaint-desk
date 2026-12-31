from fastapi import FastAPI,HTTPException,Response
import model
import llm
import json
from pydantic import ValidationError
import asyncio

app=FastAPI(title="api to post complaints")

@app.post("/complaint")
async def complaint_box(request:model.Csv_Loaded,status_code=200, response_model=model.LLM_Response):
 try:
   print("request went",request)
   client = await llm.client_creation()
   response = await llm.start_chat(loaded_class=request, client=client)
   result = model.LLM_Response(**json.loads(response))
   print("\nClassification result:")
   print(result)
 except (ValidationError, json.JSONDecodeError) as ve:
        print("Response validation/parsing error:", ve)
        return Response(status_code=400,content=ve.errors()[0])
                
 return result