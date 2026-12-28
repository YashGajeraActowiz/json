import json,os

open ("decathlon.json", "r")
data=json.load(open("decathlon.json"))
# print(json.dumps(data, indent=4))

d={}

d["modelId"]=data["reducer"]["productPage"]["size"]["modelId"]
d["brand"]=data["reducer"]["productPage"]["activeProduct"]["brand"]
d["madeIn"]=data["reducer"]["productPage"]["activeProduct"]["madeIn"]
d["product_name"]=data["reducer"]["productPage"]["activeProduct"]["description"]["productName"]
d["productNameOriginal"]=data["reducer"]["productPage"]["activeProduct"]["description"]["productNameOriginal"]
d["descriptionShort"]=data["reducer"]["productPage"]["activeProduct"]["description"]["descriptionShort"]
d["stock"]=data["reducer"]["productPage"]["activeProduct"]["stockNotification"]["message"]
d["gender"]=data["reducer"]["productPage"]["activeProduct"]["description"]["informationConcept"]["gender"]
d["sportPractice"]=data["reducer"]["productPage"]["activeProduct"]["description"]["informationConcept"]["sportPractice"]
d["finalPrice"]=data["reducer"]["productPage"]["activeProduct"]["priceForFront"]["finalPrice"]
d["slashedPrice"]=data["reducer"]["productPage"]["activeProduct"]["priceForFront"]["slashedPrice"]

seller=["sellerId","sellerName","sellerImage","cin","address","phone","email","policyUrl"]
d["seller"]={i: data["reducer"]["productPage"]["activeProduct"]["sellerDetail"][i] for i in seller}

pro_specification_keys=[]
for i in range(len(data["reducer"]["productPage"]["activeProduct"]["description"]["informationConcept"]["structuring"])):
    pro_specification_keys.append(data["reducer"]["productPage"]["activeProduct"]["description"]["informationConcept"]["structuring"][i]["name"])
pro_specification_values=[]
for i in range(len(data["reducer"]["productPage"]["activeProduct"]["description"]["informationConcept"]["structuring"])):
    pro_specification_values.append(data["reducer"]["productPage"]["activeProduct"]["description"]["informationConcept"]["structuring"][i]["description"])
d["product_specification"]={pro_specification_keys[i]: pro_specification_values[i] for i in range(len(pro_specification_keys))}

technical_information_keys=[]
for i in range(len(data["reducer"]["productPage"]["activeProduct"]["description"]["informationConcept"]["technicalInformation"])):
    technical_information_keys.append(data["reducer"]["productPage"]["activeProduct"]["description"]["informationConcept"]["technicalInformation"][i]["name"]) 
technical_information_values=[]
for i in range(len(data["reducer"]["productPage"]["activeProduct"]["description"]["informationConcept"]["technicalInformation"])):
    technical_information_values.append(data["reducer"]["productPage"]["activeProduct"]["description"]["informationConcept"]["technicalInformation"][i]["description"])
d["technical_information"]={technical_information_keys[i]: technical_information_values[i] for i in range(len(technical_information_keys))}

benefits_keys=[]
for i in range(len(data["reducer"]["productPage"]["activeProduct"]["description"]["benefits"])):
    benefits_keys.append(data["reducer"]["productPage"]["activeProduct"]["description"]["benefits"][i]["name"])
benefits_values=[]
for i in range(len(data["reducer"]["productPage"]["activeProduct"]["description"]["benefits"])):
    benefits_values.append(data["reducer"]["productPage"]["activeProduct"]["description"]["benefits"][i]["description"])
d["benefits"]={benefits_keys[i]: benefits_values[i] for i in range(len(benefits_keys))}

d["articals"]=[]
for j in range(len(data["reducer"]["productPage"]["productsList"][0]["articles"])):
    x={}
    x["a_id"]=data["reducer"]["productPage"]["productsList"][0]["articles"][j]["articleId"]
    x["made_in"]=data["reducer"]["productPage"]["productsList"][0]["articles"][j]["madeIn"]
    x["size"]=data["reducer"]["productPage"]["productsList"][0]["articles"][j]["attribute"]["attributeValue"]
    x["price"]={"mrp": data["reducer"]["productPage"]["productsList"][0]["articles"][j]["price"]["mrp"],
        "finalPrice": data["reducer"]["productPage"]["productsList"][0]["articles"][j]["priceForFront"]["finalPrice"],
        "discount": data["reducer"]["productPage"]["productsList"][0]["articles"][j]["price"]["reductionAmount"],
        }
    x["chest_size"] = data["reducer"]["productPage"]["productsList"][0]["articles"][j]["sizeMeasurements"]["sizeMeasure"]
    x["provider"]=data["reducer"]["productPage"]["productsList"][0]["articles"][j]["provider"]
    d["articals"].append(x)
    
d["images"] = []
for j in range(len(data["reducer"]["productPage"]["productsList"][0]["images"])):
    d["images"].append(data["reducer"]["productPage"]["productsList"][0]["images"][j]["url"])

d["review"]={
    "rating":data["reducer"]["productPage"]["productsList"][0]["review"]["averageRating"],
    "rating_count":data["reducer"]["productPage"]["productsList"][0]["review"]["count"],
    "recomend_count":data["reducer"]["productPage"]["productsList"][0]["review"]["countRecommended"]
}

d["other_colors"]=[]
for i in range(len(data["reducer"]["productPage"]["productsList"])):
    x={}
    if i !=0:
        x["p_id"]=data["reducer"]["productPage"]["productsList"][i]["modelId"]
        x["product_name"]=data["reducer"]["productPage"]["productsList"][i]["description"]["productName"]
        x["rating"]=data["reducer"]["productPage"]["productsList"][i]["review"]["averageRating"]
        x["review_count"]=data["reducer"]["productPage"]["productsList"][i]["review"]["count"]
        x["final_price"]=data["reducer"]["productPage"]["productsList"][i]["priceForFront"]["finalPrice"]
        x["total_price"]=data["reducer"]["productPage"]["productsList"][i]["articles"][0]["price"]["mrp"]
        x["images"]=[]
        for j in range(len(data["reducer"]["productPage"]["productsList"][i]["images"])):
            x["images"].append(data["reducer"]["productPage"]["productsList"][i]["images"][j]["url"])
        d["other_colors"].append(x)
print(json.dumps(d, indent=4))