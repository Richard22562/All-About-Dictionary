Dictionary={}
Dictionary1={"Number":1, "String":"Hi", "Float":99.99, "Boolean":True}
print(len(Dictionary1))
print(Dictionary1.copy())
print(Dictionary1.items())
print(Dictionary1.values())
print(Dictionary1.get("String"))
print(Dictionary1["String"])
Dictionary1["Q"]="A"
Dictionary1.update({"Number1":999, "Number2":9999999})
print(Dictionary1)
Dictionary1.popitem()
print(Dictionary1)