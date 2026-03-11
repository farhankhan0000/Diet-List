from fastapi import FastAPI , Body, Path
from pydantic import BaseModel, Field
from typing import Optional

class Diet():
    Food_id : int
    Food : str
    Amount : str
    Calories : str
    Protein : str
    Fat : str

    def __Init__(self, Food_id, Food, Amount, Calories, Protein, Fat):
        self.Food_id = Food_id
        self.Food = Food
        self.Amount = Amount
        self.Calories = Calories
        self.Protein = Protein
        self.Fat = Fat

my_diet = [
    Diet(1, "Chicken", "100 gram", "300 in cooked state", "30 gram Protein", "4 gram fat"),
    Diet(2, "Soyabean", "100 gram", "200 in cooked state", "20 gram Protein", "5 gram fat"),
    Diet(3, "Eggs", "5 pieces", "400 in whole egg cooked state", "31 gram Protein", "25 gram fats"),
    Diet(4, "Paneer", "100 gram", "330 in cooked state", "22 gram Protein", "25 gram fat"),
    Diet(5, "Peanut butter", "50 gram", "294 in normal state", "12 gram", "26 gram")
]
app = FastAPI()

class food_request(BaseModel):
    Food_id : Optional[int] = Field(None, description= "optional id")
    Food : str = Field(min_length= 3, max_length= 200)
    Amount : str = Field(min_length= 8, max_length= 100)
    Calories : str = Field(min_length= 10, max_length= 100)
    Protein : str = Field(min_length= 7, max_length= 100)
    Fat : str = Field(min_length= 7, max_length= 100)

    model_config = {
        "json_schema_extra":{
            "example" : {
        "Food" : "Rice Cake",
        "Amount" : "100 grams",
        "Calories" : "500 calories",
        "Protein" : "20 grams",
        "Fat" : "25 grams"
            }
        }
    }



@app.get("/diet")
async def get_diet():
    return my_diet

@app.get("/diet/{food_name}")
async def get_diet(food_name : str = Field(min_length= 3, max_length= 200)):
    for items in my_diet:
        if items.get("Food").casefold() == food_name.casefold():
            return items
        
@app.post("/diet/")
async def create_diet(food : food_request):
    my_diet.append(food)
    return food

@app.delete("/diet/{food_name}")
async def delete_diet(food_name : str = Field(min_length= 3, max_length= 100)):
    for items in my_diet:
        if items.get("Food").casefold() == food_name.casefold():
            my_diet.remove(items)
            return
        
@app.put("/diet/update/{food_name}")
async def update_diet(food_name : str = Field(min_length= 3, max_length= 200), updated_food = Body()):
    for i in range(len(my_diet)):
        if my_diet[i].get("Food").casefold() == food_name.casefold():
            my_diet[i] = updated_food
            return my_diet[i]
        
def get_id(diet: Diet):
    if len(my_diet) > 0:
        diet.Food_id = my_diet[-1].Food_id + 1

    else:
        diet.Food_id = 1

    return diet
        