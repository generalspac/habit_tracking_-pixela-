import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

#create our user account
USER_NAME=os.getenv("USERNAME")
TOKEN=os.getenv("TOKEN")
User_endpoint="https://pixe.la/v1/users"
parameters={
    'token':TOKEN,
    'username':USER_NAME,
    'agreeTermsOfService':'yes',
    'notMinor':'yes'

}

#response=requests.post(url=User_endpoint,json=parameters)
#(response.text)
#create our graph
graph_endpoint=f"{User_endpoint}/{USER_NAME}/graphs"
graph_header={
    'X-USER-TOKEN':TOKEN
}
graph_parameters={
    'id':'graphe',
    'name':'learning graph',
    'unit':'hour',
    'type':'float',
    'color':'shibafu'
}

#graph_response=requests.post(url=graph_endpoint,json=graph_parameters,headers=graph_header)
#print(graph_response.text)
def add_pixel(**kwargs):
    global graph_header
    today=datetime.now()
    pixel_endpoint=f"https://pixe.la/v1/users/{USER_NAME}/graphs/{kwargs['graph_id']}"
    pixel_parameters={
        'date':today.strftime('%Y%m%d'),
        'quantity':kwargs['quantity']
    }
    pixel_response=requests.post(url=pixel_endpoint,json=pixel_parameters,headers=graph_header)
    print(pixel_response.text)

add_pixel(quantity='4',graph_id='graphe')



"""improvement,
we can create a database like json file , txt file or csv where we store our datas,
everyday then fit our code with that data in order to update our tracking habits"""
"""(i'm writting  this in order  i can remember this is a way to improve my code when i open it)"""