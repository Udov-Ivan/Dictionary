def change_coordinates(x1, y1, x2, y2, dict):

    dict["coordinates"] = [[x1, y1], [x2, y2]]
    dict["width"] = abs(x2 - x1)
    dict["height"] = abs(y2 - y1)
    return dict

rectangle={"width": 10, "height": 6, "color": "blue", "coordinates": [[0,6],[10,0]]}

# figures = [{"width": 10, "height": 6, "color": "blue", "coordinates": [[0,6],[10,0]]},
#            {"width": 7, "height": 8, "color": "blue", "coordinates": [[0,8],[7,0]]}]
# for figure in figures:
#     print(figure["coordinates"])

rectangle=change_coordinates(1, 7, 4, 4, rectangle)
print(rectangle)
