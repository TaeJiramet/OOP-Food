class Recipe:
    def __init__(self, recipe_name: str, quantity: float, unit_name: str):
        # กำหนดแอตทริบิวต์แบบ Private (-) ตรงตามแผนภาพ UML {06B2D916-9B2C-41FB-9A81-20717C676CFA}.png
        self.__recipeName: str = recipe_name
        self.__quantity: float = quantity
        self.__unitName: str = unit_name

    def get_recipe_name(self) -> str:
        return self.__recipeName

    def get_quantity(self) -> float:
        return self.__quantity

    def get_unit_name(self) -> str:
        return self.__unitName