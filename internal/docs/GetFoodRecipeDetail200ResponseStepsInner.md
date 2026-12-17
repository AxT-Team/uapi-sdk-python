# GetFoodRecipeDetail200ResponseStepsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**image** | **str** | 步骤配图（部分步骤可能无配图） | [optional] 
**step** | **int** |  | [optional] 
**text** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_food_recipe_detail200_response_steps_inner import GetFoodRecipeDetail200ResponseStepsInner

# TODO update the JSON string below
json = "{}"
# create an instance of GetFoodRecipeDetail200ResponseStepsInner from a JSON string
get_food_recipe_detail200_response_steps_inner_instance = GetFoodRecipeDetail200ResponseStepsInner.from_json(json)
# print the JSON string representation of the object
print(GetFoodRecipeDetail200ResponseStepsInner.to_json())

# convert the object into a dict
get_food_recipe_detail200_response_steps_inner_dict = get_food_recipe_detail200_response_steps_inner_instance.to_dict()
# create an instance of GetFoodRecipeDetail200ResponseStepsInner from a dict
get_food_recipe_detail200_response_steps_inner_from_dict = GetFoodRecipeDetail200ResponseStepsInner.from_dict(get_food_recipe_detail200_response_steps_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


