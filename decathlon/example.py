import json

with open('decathlon.json', 'r', encoding='utf-8') as f:
    data=json.load(f)

product_details=data.get('reducer',{}).get('productPage',{}).get('activeProduct',{}).get('description',{})
# for p in product_details:
#     if pr==""
#     pro
product_name=product_details.get('productName',None)
# print(product_name)
output={
    "product_name":product_name
}

with open('ex_output.json', 'w', encoding='utf-8') as f:
    json.dump(output,f,indent=4)