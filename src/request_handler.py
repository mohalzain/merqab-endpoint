from pydantic import ValidationError
from llm import generate_classification
from validation_model import Request_validation
from fastapi import Request, Response
from dotenv import load_dotenv
from os import getenv

ENV_PATH = '../.env'

load_dotenv(ENV_PATH)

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
                    status = gen['status']
                    if status == 'sucess':
                        classificatin = gen['classification']
                        reason = gen['reason']
                        print(status)
                        print(classificatin)
                        print(reason)
                        return {'status':'success','classification':classificatin, 'description': reason}
                    else:
                        res.status_code = 502
                        return gen
                else:
                    res.status_code = 403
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