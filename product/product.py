import json
with open('product.json', 'r', encoding='utf-8') as f:
    data=json.load(f)

# print(json.dumps(data, indent=4))
# name : product.productDetails.name
# brand : product.productDetails.brandName
# image : product.productDetails.images[16].url

product_d=data.get("product",{}).get("productDetails",{})
name=product_d.get("name",None)
brand=product_d.get("brandName",None)
image=[]
for i in product_d.get("images",{}):
    if i.get("url", {}) not in image:
        if "473Wx593H" in i.get("url", {}):
            image.append(i.get("url", {}))


# price : product.productDetails.baseOptions[0].options[0].priceData.value
# discount_percentage : product.productDetails.baseOptions[0].options[0].priceData.discountPercent
# disount_price : product.productDetails.baseOptions[0].options[0].priceData.discountValue
price=""
discount_percentage=""
disount_price=""
colour=[]
return_policy=""
for i in product_d.get("baseOptions",{}):
    for j in i.get("options",{}):
        price=j.get("priceData",{}).get("value",{})
        discount_percentage=j.get("priceData",{}).get("discountPercent",{})
        disount_price=j.get("priceData",{}).get("discountValue",{})
        colour.append(j.get("color",{}))
        return_policy=j.get("returnContent",{})

# colour:product.productDetails.baseOptions[0].options[1].color
#
size=[]
for i in data.get("product",{}).get("sizeData",{}).get("sizechart",{}):
    for j in i.get("brickBrandSizes",{}):
        size.append(j.get("sizeName",{}))
# size :product.sizeData.sizechart[0].brickBrandSizes[0].sizeName
#

disount_codes=[]
for i in product_d.get("potentialPromotions",{}):
    d={}
    d["code"]=i.get("code",{})
    d["description"]=i.get("description",{})
    d["maxSavingPrice"]=i.get("maxSavingPrice",{})
    disount_codes.append(d)


# discount_code
# code:product.productDetails.potentialPromotions[0].code
# description : product.productDetails.potentialPromotions[0].description
# maxSavingPrice : product.productDetails.potentialPromotions[0].maxSavingPrice

# product.productDetails.featureData[0].featureValues[0].value

product_details_key=["Size Tip","Mood","Bottomwear Fabric","Length","Package Contains","Set Type","Wash Care","Fabric Detail"]
product_details_value=[]
for i in product_d.get("featureData",{}):
    product_details_value.append(i.get("featureValues",{})[0].get("value",{}))

product_details={}
for i in range(len(product_details_key)):
    product_details[product_details_key[i]]=product_details_value[i]

# product.productDetails.ourPromise
our_promises=product_d.get("ourPromise",{})

output={
    "name":name,
    "brand":brand,
    "images":image,
    "price":price,
    "discount_percentage":discount_percentage,
    "disount_price":disount_price,
    "colour":colour,
    "size":size,
    "disount_codes":disount_codes,
    "product_details":product_details,
    "return_policy":return_policy,
    "our_promises":our_promises
}
f1=open("ans.json","w")
json.dump(output,f1,indent=4)
f1.close()
print(json.dumps(output,indent=4))