from fastapi import FastAPI , Body, Path, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from starlette import status
class Diet():
    Food_id : int
    Food : str
    Amount : str
    Calories : str
    Protein : str
    Fat : str

    def __init__(self, Food_id, Food, Amount, Calories, Protein, Fat):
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
    Food : str = Field(min_length= 2, max_length= 200)
    Amount : str = Field(min_length= 2, max_length= 100)
    Calories : str = Field(min_length= 2, max_length= 100)
    Protein : str = Field(min_length= 2, max_length= 100)
    Fat : str = Field(min_length= 2, max_length= 100)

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



@app.get("/diet", status_code=status.HTTP_200_OK)
async def get_diet():
    return my_diet

@app.get("/diet/{food_name}", status_code=status.HTTP_200_OK)
async def get_diet(food_name : str = Path(min_length= 3, max_length= 200)):
    for items in my_diet:
        if items.Food.casefold() == food_name.casefold():
            return items
    
    raise HTTPException(status_code= 404, detail="Not Found")

@app.post("/diet/", status_code=status.HTTP_201_CREATED)
async def create_diet(food : food_request):
    new_food = Diet(**food.model_dump())
    print(type(new_food))
    my_diet.append(get_id(new_food))
    

@app.delete("/diet/{food_name}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_diet(food_name : str = Path(min_length= 3, max_length= 100)):
    diet_changed = False
    for items in my_diet:
        if items.Food.casefold() == food_name.casefold():
            my_diet.remove(items)
            diet_changed = True
            return
    if not diet_changed:    
        raise HTTPException(status_code=404, detail="Item not found")
        
@app.put("/diet/update/{food_name}", status_code=status.HTTP_204_NO_CONTENT)
async def update_diet(food_name : str = Path(min_length= 3, max_length= 200), updated_food = Body()):
    diet_changed = False
    for i in range(len(my_diet)):
        if my_diet[i].get("Food").casefold() == food_name.casefold():
            my_diet[i] = updated_food
            diet_changed = True
            return my_diet[i]
    if not diet_changed:   
        raise HTTPException(status_code=404, detail="Item not found")
        
def get_id(diet: Diet):
    if len(my_diet) > 0:
        diet.Food_id = my_diet[-1].Food_id + 1

    else:
        diet.Food_id = 1

    return diet
        