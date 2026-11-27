import json
import os
import re
from decimal import Decimal
import boto3
from botocore.exceptions import ClientError

table = boto3.resource('dynamodb').Table(os.environ.get('TABLE_NAME', 'StudentHub'))

def reply(code, body):
    return {'statusCode': code, 'headers': {'Content-Type': 'application/json'},
            'body': json.dumps(body, default=lambda v: int(v) if isinstance(v, Decimal) else str(v))}

def validate(data):
    limits = {'roll': 40, 'name': 100, 'email': 150, 'course': 30, 'branch': 80}
    item = {}
    for key, limit in limits.items():
        value = data.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            raise ValueError('Invalid ' + key)
        item[key] = value.strip()
    if not re.fullmatch(r'[A-Za-z0-9_-]+', item['roll']):
        raise ValueError('Invalid roll number')
    if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', item['email']):
        raise ValueError('Invalid email')
    semester = data.get('semester')
    if type(semester) is not int or not 1 <= semester <= 8:
        raise ValueError('Invalid semester')
    item['semester'] = semester
    return item

academic_table = boto3.resource('dynamodb').Table(os.environ.get('ACADEMIC_TABLE', 'StudentHubAcademic'))
ACADEMIC_FIELDS = {'attendance': ['roll','date','status','id'], 'exams': ['roll','subject','exam','marks','maximum','id'], 'calendar': ['title','date','type','id'], 'notices': ['title','message','date','id'], 'myprofile': ['name','email','department']}

def academic(method, key, event):
    if key not in ACADEMIC_FIELDS:
        return reply(404, {'message':'Unknown academic module'})
    if method == 'GET':
        return reply(200, academic_table.get_item(Key={'module':key}, ConsistentRead=True).get('Item',{}).get('rows',[]))
    if method != 'PUT': return reply(405, {'message':'Method not allowed'})
    rows = json.loads(event.get('body') or '[]')
    if not isinstance(rows,list) or len(rows)>500 or len(json.dumps(rows).encode())>300000:
        raise ValueError('Invalid or oversized record list')
    for row in rows:
        if not isinstance(row,dict) or set(row)!=set(ACADEMIC_FIELDS[key]) or any(not isinstance(v,str) or not v.strip() or len(v)>1000 for v in row.values()):
            raise ValueError('Invalid academic record')
        if key=='attendance' and row['status'] not in ('Present','Absent','Late'): raise ValueError('Invalid attendance status')
        if key=='exams' and not (0 <= int(row['marks']) <= int(row['maximum']) and int(row['maximum'])>0): raise ValueError('Invalid marks')
    academic_table.put_item(Item={'module':key,'rows':rows})
    return reply(200, {'message':'Saved'})

def lambda_handler(event, context):
    method = event.get('requestContext', {}).get('http', {}).get('method')
    roll = (event.get('pathParameters') or {}).get('roll')
    try:
        params = event.get('pathParameters') or {}
        module = params.get('module') or params.get('type')

        if module:
            return academic(method, module, event)
        if method == 'GET' and not roll:
            result = table.scan(Limit=100)
            items = result['Items']
            while 'LastEvaluatedKey' in result and len(items) < 1000:
                result = table.scan(Limit=100, ExclusiveStartKey=result['LastEvaluatedKey'])
                items.extend(result['Items'])
            return reply(200, sorted(items, key=lambda s: s['roll']))
        if method in ('POST', 'PUT'):
            data = json.loads(event.get('body') or '{}')
            if not isinstance(data, dict): raise ValueError('Expected JSON object')
            item = validate(data)
            if method == 'PUT' and roll != item['roll']: raise ValueError('Roll number cannot change')
            condition = 'attribute_not_exists(roll)' if method == 'POST' else 'attribute_exists(roll)'
            table.put_item(Item=item, ConditionExpression=condition)
            return reply(201 if method == 'POST' else 200, {'message': 'Saved'})
        if method == 'DELETE' and roll:
            table.delete_item(Key={'roll': roll}, ConditionExpression='attribute_exists(roll)')
            return reply(200, {'message': 'Deleted'})
        return reply(405, {'message': 'Method not allowed'})
    except ValueError as exc:
        return reply(400, {'message': str(exc)})
    except ClientError as exc:
        if exc.response['Error']['Code'] == 'ConditionalCheckFailedException':
            return reply(409 if method == 'POST' else 404, {'message': 'Duplicate roll number' if method == 'POST' else 'Student not found'})
        print(exc)
        return reply(500, {'message': 'Database request failed'})
