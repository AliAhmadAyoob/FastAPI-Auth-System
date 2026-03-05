from auth.hashing import hash_password
import string
import re
import random


user_data = []
generated_ids = []
analyze_text_result = []


def text_inspection(text: str):
    total_words = len(re.findall(r'\b\w+\b',text))
    special_characters = 0
    characters = set(string.punctuation)
    for char in text:
        if not char.isalnum() or char.isspace():
            if char in characters:
                special_characters += 1
    case_upper = sum(1 for char in text if char.isupper())
    return total_words, special_characters,case_upper

def leave_a_message(text: str,id:str):
    total_words, special_characters,case_upper = text_inspection(text)
    data = {'id':id,'text':text,'total_words':total_words,'special_characters':special_characters,'case_upper':case_upper}
    analyze_text_result.append(data)
    return {'text': text.upper(), 'No. of words': total_words, 'No. of special characters': special_characters,'Upper case characters':case_upper}

def generate_id():
    alphabet = string.ascii_uppercase + string.digits
    unique_id = ''.join(random.choices(alphabet,k=4 ))
    return unique_id

def create_user_logic(name:str,email:str,username:str,password:str,text:str):
    id = generate_id()
    if len(user_data)>=1:
        for user in user_data:
            if user['username']==username and user['email']==email:
                return {'message': 'User already exists'}
    if id not in generated_ids:
        generated_ids.append(id)
        user_data.append({'name':name,'email':email,'username':username,'password':hash_password(password),'id':id})
        leave_a_message(text,id)
        return {'username':username,'email':email,'id':id}
    
def get_users():
    return user_data
def get_user_by_id(user_id:str):
    for user in user_data:
        if user_id == user['id']:
            return user
    return {'message': 'User not found'}
    
def update_user_by_id(user_id:str,name:str,email:str,username:str,password:str):
    for user in user_data:
        if user['id'] == user_id:
            user['name'] = name
            user['email'] = email
            user['username'] = username
            user['password'] = hash_password(password)
            return {'message': 'User updated successfully'}
        
def delete_user_by_id(user_id:str):
    for user in user_data:
        if user_id == user['id']:
            user_data.remove(user)
            return {'message': 'User deleted successfully'}
    return {'message': 'User not found'}

def analyze_results_by_id(user_id:str):
    for data in analyze_text_result:
        if data['id'] == user_id:
            return {'text': data['text'], 'No. of words': data['total_words'], 'No. of special characters': data['special_characters'],'Upper case characters': data['case_upper']}
    return {'message': 'User not found'}

