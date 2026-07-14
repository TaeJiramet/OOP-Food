from typing import List
from recipe import Recipe

class Food:
    def __init__(self, name: str, category: str):
        # กำหนดแอตทริบิวต์แบบ Private (-) และแอตทริบิวต์เก็บลิสต์ออบเจกต์ Recipe ตามแผนภาพ UML {06B2D916-9B2C-41FB-9A81-20717C676CFA}.png
        self.__nameTh: str = name
        self.__category: str = category
        self.__recipeList: List[Recipe] = []

    def addRecipe(self, recipe: Recipe) -> None:
        self.__recipeList.append(recipe)

    def display(self) -> None:
        print(f"ชื่ออาหาร: {self.__nameTh}")
        print(f"หมวดหมู่: {self.__category}")
        print("ส่วนผสม/วิธีทำ:")
        if not self.__recipeList:
            print("  - ไม่มีข้อมูลส่วนผสม")
        for idx, recipe in enumerate(self.__recipeList, 1):
            print(f"  {idx}. {recipe.get_recipe_name()} จำนวน {recipe.get_quantity()} {recipe.get_unit_name()}")

    def get_name(self) -> str:
        return self.__nameTh

    def get_category(self) -> str:
        return self.__category