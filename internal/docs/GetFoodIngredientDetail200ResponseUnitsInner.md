# GetFoodIngredientDetail200ResponseUnitsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **str** |  | [optional] 
**calory** | **str** | 该单位对应热量 | [optional] 
**unit** | **str** |  | [optional] 
**weight** | **str** | 该单位对应克重 | [optional] 

## Example

```python
from uapi.models.get_food_ingredient_detail200_response_units_inner import GetFoodIngredientDetail200ResponseUnitsInner

# TODO update the JSON string below
json = "{}"
# create an instance of GetFoodIngredientDetail200ResponseUnitsInner from a JSON string
get_food_ingredient_detail200_response_units_inner_instance = GetFoodIngredientDetail200ResponseUnitsInner.from_json(json)
# print the JSON string representation of the object
print(GetFoodIngredientDetail200ResponseUnitsInner.to_json())

# convert the object into a dict
get_food_ingredient_detail200_response_units_inner_dict = get_food_ingredient_detail200_response_units_inner_instance.to_dict()
# create an instance of GetFoodIngredientDetail200ResponseUnitsInner from a dict
get_food_ingredient_detail200_response_units_inner_from_dict = GetFoodIngredientDetail200ResponseUnitsInner.from_dict(get_food_ingredient_detail200_response_units_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


