
rectangle={"width": 10, "height": 6, "color": "blue", "coordinates": [[0,6],[7,0]]}

print(rectangle["height"])
print(rectangle["coordinates"][1])
print(rectangle.get("width"))
print(rectangle.get("area"))

if rectangle.get("area") == None:
    rectangle["area"] = rectangle["width"] * rectangle["height"]