# GetFoodRecipeDetail200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**category** | **str** |  | [optional] 
**cover** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**ingredients** | **List[str]** |  | [optional] 
**rating** | **str** | 综合评分（满分 10 分） | [optional] 
**steps** | [**List[GetFoodRecipeDetail200ResponseStepsInner]**](GetFoodRecipeDetail200ResponseStepsInner.md) |  | [optional] 
**title** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_food_recipe_detail200_response import GetFoodRecipeDetail200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetFoodRecipeDetail200Response from a JSON string
get_food_recipe_detail200_response_instance = GetFoodRecipeDetail200Response.from_json(json)
# print the JSON string representation of the object
print(GetFoodRecipeDetail200Response.to_json())

# convert the object into a dict
get_food_recipe_detail200_response_dict = get_food_recipe_detail200_response_instance.to_dict()
# create an instance of GetFoodRecipeDetail200Response from a dict
get_food_recipe_detail200_response_from_dict = GetFoodRecipeDetail200Response.from_dict(get_food_recipe_detail200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


