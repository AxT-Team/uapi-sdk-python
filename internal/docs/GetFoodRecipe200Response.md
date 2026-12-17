# GetFoodRecipe200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | [optional] 
**items** | [**List[GetFoodRecipe200ResponseItemsInner]**](GetFoodRecipe200ResponseItemsInner.md) |  | [optional] 
**keyword** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_food_recipe200_response import GetFoodRecipe200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetFoodRecipe200Response from a JSON string
get_food_recipe200_response_instance = GetFoodRecipe200Response.from_json(json)
# print the JSON string representation of the object
print(GetFoodRecipe200Response.to_json())

# convert the object into a dict
get_food_recipe200_response_dict = get_food_recipe200_response_instance.to_dict()
# create an instance of GetFoodRecipe200Response from a dict
get_food_recipe200_response_from_dict = GetFoodRecipe200Response.from_dict(get_food_recipe200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


