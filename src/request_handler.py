from pydantic import ValidationError
from llm import generate_classification
from validation_model import Request_validation
from fastapi import Request, Response
from dotenv import load_dotenv
from os import getenv

load_dotenv('../.env')

PASSWORD = api = getenv('PASSWORD')

print(PASSWORD)

async def request_handler(req: Request,res: Response):
    try:
        content_type = req.headers['content-type']
        print('hello')
        print(content_type)
    except:
        res.status_code = 403
        return {'status':'failed','message':'missing content-type header'}
    
    if 'application/json' in content_type:
        try:
            data = await req.json()
            res.status_code = 200
            try:
                data = Request_validation(**data)
                print(data)
                if data.password == PASSWORD:
                    gen = await generate_classification(data.title,data.description)
                    print(gen)
                    print(gen.classification)
                    print(gen.reason)
                    return {'status':'success','classification': gen.classification, 'description': gen.reason}
                else:
                    return {'status':'failed','message':'U WILL NEVER KNOW'}
            except ValidationError as e:
                res.status_code = 403
                errs = []
                for i in e.errors():
                    errs.append({'error_type': i['type'],'error_field':i['loc'],'message':i['msg']})
                return {'status':'failed', 'error':errs}
        except:
            res.status_code = 403
            return({'status':'failed','msg':'bad json'})

    else:
        res.status_code = 403
        return {'status':'failed','message':'data should only be send as JSON'}