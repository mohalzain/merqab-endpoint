import os
import asyncio
from openai import AsyncOpenAI
from dotenv import load_dotenv
from validation_model import Response_validation

load_dotenv('../.env')

api = os.getenv('OPENAI_API_KEY')

LLM = AsyncOpenAI(api_key=api)

SYSTEM_PROMPT = '''
You are an automated security incident classification system. Analyze the provided report title and description (which may be in Arabic, English, or a mix of both) to assess the severity of the security event.

### Classification Criteria
* **CRITICAL**: Immediate danger to human life or safety, active physical intrusion or violence, fire, hazardous leaks, structural collapse, or critical infrastructure/security system failure requiring urgent response.
* **MEDIUM**: Potential safety hazards, suspicious activity without immediate threat, minor property damage, unauthorized access to non-sensitive areas, or malfunctioning equipment that requires timely attention.
* **LOW**: Routine maintenance issues, minor cosmetic damage, general inquiries, false alarms, or non-urgent observations with no immediate security or safety risk.

### Instructions
1. Analyze both the title and description carefully to determine the urgency and potential impact of the incident.
2. Assign exactly one severity level strictly in lowercase English: `low`, `medium`, or `critical`. Never translate this value.
3. Provide a brief, objective 1-sentence justification for the classification in the same language used in the report's title and description (Arabic if the input is Arabic, English if the input is English).

'''




async def generate_classification(title: str,description: str):
    try:
        response = await LLM.responses.parse(
            model='gpt-6-luna',
            input=[
                {'role':'system','content':SYSTEM_PROMPT},
                {'role':'user','content':f'''
                The provided report title: {title}

                The provided report description: {description}
                '''}
            ],
            text_format = Response_validation
        )
    except:
        return {'status':'failed','message':'LLM failed to generate a response'}
    return {'status':'sucess','classification':response.output_parsed.classification,'reason':response.output_parsed.reason}
