# GetFoodIngredient404Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** |  | [optional] 
**message** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_food_ingredient404_response import GetFoodIngredient404Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetFoodIngredient404Response from a JSON string
get_food_ingredient404_response_instance = GetFoodIngredient404Response.from_json(json)
# print the JSON string representation of the object
print(GetFoodIngredient404Response.to_json())

# convert the object into a dict
get_food_ingredient404_response_dict = get_food_ingredient404_response_instance.to_dict()
# create an instance of GetFoodIngredient404Response from a dict
get_food_ingredient404_response_from_dict = GetFoodIngredient404Response.from_dict(get_food_ingredient404_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


