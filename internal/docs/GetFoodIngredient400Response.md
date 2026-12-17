# GetFoodIngredient400Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** |  | [optional] 
**message** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_food_ingredient400_response import GetFoodIngredient400Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetFoodIngredient400Response from a JSON string
get_food_ingredient400_response_instance = GetFoodIngredient400Response.from_json(json)
# print the JSON string representation of the object
print(GetFoodIngredient400Response.to_json())

# convert the object into a dict
get_food_ingredient400_response_dict = get_food_ingredient400_response_instance.to_dict()
# create an instance of GetFoodIngredient400Response from a dict
get_food_ingredient400_response_from_dict = GetFoodIngredient400Response.from_dict(get_food_ingredient400_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


