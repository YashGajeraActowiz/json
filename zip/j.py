import gzip,json

dataa=json.load(gzip.open("440010_3NHJRHCBSM.json.gz", "rt", encoding="utf-8"))
# print(json.dumps(dataa,indent=4))

output={"items":[]}

# data.cards[4].card.card.gridElements.infoWithStyle.items[0].displayName
item=dataa.get("data",{}).get("cards",{})[4].get("card",{}).get("card",{}).get("gridElements",{}).get("infoWithStyle",{})

for i in item.get("items",{}):
    d={}
    d["displayName"]=i.get("displayName")
    d["Brand"]=i.get("brand")

    variation=[]
    # data.cards[4].card.card.gridElements.infoWithStyle.items[0].variations[0].skuId
    for j in i.get("variations"):

        v={}
        v["skuId"]=j.get("skuId")
        v["spinId"]=j.get("spinId")
        v["quantity"]=j.get("quantityDescription")
        # v["imageIds"]=f"https://media-assets.swiggy.com/swiggy/"+j.get("imageIds")
        v["imageIds"]=[]
        for img in j.get("imageIds"):
                v["imageIds"].append(f"https://media-assets.swiggy.com/swiggy/"+img)
        v["mrp"]=j.get("price",{}).get("mrp",{}).get("units")
        v["currencyCode"]=j.get("price",{}).get("mrp",{}).get("currencyCode")
        v["offerPrice"]=j.get("price",{}).get("offerPrice",{}).get("units")
        v["discountValue"]=j.get("price",{}).get("discountValue",{}).get("units")
        v["offerApplied"]=j.get("price",{}).get("offerApplied",{}).get("listingDescription",{})
        # data.cards[4].card.card.gridElements.infoWithStyle.items[0].variations[0].cartAllowedQuantity.allowedQuantity
        v["cartAllowedQuantity"]=j.get("cartAllowedQuantity",{}).get("allowedQuantity")
        # data.cards[4].card.card.gridElements.infoWithStyle.items[0].variations[0].inventory.inStock
        v["inStock"]=j.get("inventory",{}).get("inStock")
        v["weightInGrams"]=j.get("weightInGrams")
        v["subCategoryType"]=j.get("subCategoryType")
        v["podId"]=j.get("podId")
        v["shortDescription"]=j.get("shortDescription")

        # m={}
        # for k in j.get("medias",{}):
        #     if k.get("id"):
        #         m["id"]=f"https://media-assets.swiggy.com/swiggy/"+k.get("id")
        #     # if k.get("thumbnailId"):
        #     m["thumbnailId"]=f"https://media-assets.swiggy.com/swiggy/"+k.get("thumbnailId")
        # v["medias"]=m

        mm = []
        for k in j.get("medias"):
            m = {}
            if k.get("id"):
                m["id"] = f"https://media-assets.swiggy.com/swiggy/" + k.get("id")
            if k.get("thumbnailId"):
                m["thumbnailId"] = f"https://media-assets.swiggy.com/swiggy/" + k.get("thumbnailId")
            mm.append(m)
        v["medias"] = mm

        if j.get("rating",{}):
            v["rate"]=j.get("rating",{}).get("value")
            v["count"]=j.get("rating",{}).get("count")

        variation.append(v)
    d["variations"]=variation
    d["productId"]=i.get("productId")
    output["items"].append(d)

# print(len(output["items"]))
# print(json.dumps(output,indent=4))
f1=open("ans.json","w")
json.dump(output,f1,indent=4)
f1.close()