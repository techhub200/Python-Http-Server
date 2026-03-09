import requests
response=requests.get("https://www.youtube.com/watch?v=LsUdoy7EH7M&list=RDMMSlHnlxDt2TQ&index=13")
print(response.status_code)
print(response.headers)
print(response.content)