# GetFoodRecipe200ResponseItemsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cover** | **str** | 封面图 | [optional] 
**id** | **str** | 菜谱唯一 ID，请原样传给详情接口 | [optional] 
**title** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_food_recipe200_response_items_inner import GetFoodRecipe200ResponseItemsInner

# TODO update the JSON string below
json = "{}"
# create an instance of GetFoodRecipe200ResponseItemsInner from a JSON string
get_food_recipe200_response_items_inner_instance = GetFoodRecipe200ResponseItemsInner.from_json(json)
# print the JSON string representation of the object
print(GetFoodRecipe200ResponseItemsInner.to_json())

# convert the object into a dict
get_food_recipe200_response_items_inner_dict = get_food_recipe200_response_items_inner_instance.to_dict()
# create an instance of GetFoodRecipe200ResponseItemsInner from a dict
get_food_recipe200_response_items_inner_from_dict = GetFoodRecipe200ResponseItemsInner.from_dict(get_food_recipe200_response_items_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


