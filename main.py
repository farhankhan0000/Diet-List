from fastapi import FastAPI , Body
from pydantic import BaseModel

my_diet = [
    {"Food" : "Chicken", "Amount" : "100 grams", "Calories" : "300 in cooked state", "Protein" : "30 grams", "Fat" : "4 grams"},
    {"Food" : "Soyabean", "Amount" : "100 grams", "Calories" : "200 in cooked state", "Protein" : "20 grams", "Fat" : "0.5 grams"},
    {"Food" : "Eggs", "Amount" : "5 pcs", "Calories" : "400 in cooked state", "Protein" : "31 grams", "Fat" : "25 grams"},
    {"Food" : "Paneer", "Amount" : "100 grams", "Calories" : "330 in cooked state", "Protein" : "22 grams", "Fat" : "25 grams"},
    {"Food" : "Peanut butter", "Amount" : "50 grams", "Calories" : "294 in normal state", "Protein" : "12 grams", "Fat" : "26 grams"},
]
app = FastAPI()


@app.get("/diet")
async def get_diet():
    return my_diet

@app.get("/diet/{food_name}")
async def get_diet(food_name : str):
    for items in my_diet:
        if items.get("Food").casefold() == food_name.casefold():
            return items
        
@app.post("/diet/")
async def create_diet(food = Body()):
    my_diet.append(food)
    return food

@app.delete("/diet/{food_name}")
async def delete_diet(food_name : str):
    for items in my_diet:
        if items.get("Food").casefold() == food_name.casefold():
            my_diet.remove(items)
            return
        
@app.put("/diet/update/{food_name}")
async def update_diet(food_name : str, updated_food = Body()):
    for i in range(len(my_diet)):
        if my_diet[i].get("Food").casefold() == food_name.casefold():
            my_diet[i] = updated_food
            return my_diet[i]