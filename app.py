import requests
# api="http://localhost:3000/mobiles"
# data=requests.get(api)
# # print(data)
# print(data.json())



# import json
# send_data={"id":"2","name":"iphone","ram":"6gb","processor":"a18"}
# json_data=json.dumps(send_data)
# res=requests.post(api,data=json_data)
# # print(res)
# print(res.json())


# import json
# new_mobile={"id":4,"name":"vivo","ram":"12gb","processor":"sd"}
# res=requests.post(api,json=new_mobile)
# res=requests.post(api,json=new_mobile)

# print(res.json())


# import json
# new_mobile={"id":4,"name":"vivo","ram":"12gb","processor":"sd"}
# res=requests.patch(api,json=new_mobile)
# print(res.json())

api="http://localhost:3000/mobiles"
res=requests.delete(api)
print(res.json())


