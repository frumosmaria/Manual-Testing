"""We interact with an api using the library"""

import requests

api = "https://dummyjson.com/products"

data = {
    "id": 1,
    "title": "Crema de maini"
}

# GET - the HTTP method that brings us all the data from the server (READ)
#https://dummyjson.com/products

response_get = requests.get(url=api)
print(response_get.status_code)
print(response_get.json())

id = 5
response_getById = requests.get(f'https://dummyjson.com/products/{id}')
print(response_getById.status_code)
print(response_getById.json())

# POST - HTTP method that sends data to the server (CREATE)
#https://dummyjson.com/products/add

api_add = "https://dummyjson.com/products/add"
response_post = requests.post(url=api_add, json=data)
print(response_post.status_code)
print(response_post.json())

# PUT/PACH - HTTP methods that update data (UPDATE)

# PUT - when we do a total update
#https://dummyjson.com/products/4

id = 4
data_put = {
    "title": "Crema"
}
response_put = requests.put(f'https://dummyjson.com/products/{id}', json=data_put)
print(response_put.status_code)
print(response_put.json())

# PATCH - when we do a partial update
#https://dummyjson.com/products/3

id = 3
data_patch = {
    "title": "Crema de ochi",
    "price": 15.5
}
response_patch = requests.patch(f'https://dummyjson.com/products/{id}', json=data_patch)
print(response_patch.status_code)
print(response_patch.json())

# DELETE - which deletes data
#https://dummyjson.com/products/8

id = 8
response_del = requests.delete(f'https://dummyjson.com/products/{id}')
print(response_del.json())

#GET all products skip & limit

param = {
    "skip": 5,
    "limit": 10
}
respons_param = requests.get(url=api, params=param)
print(respons_param.json())