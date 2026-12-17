# GetFoodIngredient200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | [optional] 
**items** | [**List[GetFoodIngredient200ResponseItemsInner]**](GetFoodIngredient200ResponseItemsInner.md) |  | [optional] 
**keyword** | **str** |  | [optional] 
**total_pages** | **int** |  | [optional] 

## Example

```python
from uapi.models.get_food_ingredient200_response import GetFoodIngredient200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetFoodIngredient200Response from a JSON string
get_food_ingredient200_response_instance = GetFoodIngredient200Response.from_json(json)
# print the JSON string representation of the object
print(GetFoodIngredient200Response.to_json())

# convert the object into a dict
get_food_ingredient200_response_dict = get_food_ingredient200_response_instance.to_dict()
# create an instance of GetFoodIngredient200Response from a dict
get_food_ingredient200_response_from_dict = GetFoodIngredient200Response.from_dict(get_food_ingredient200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


