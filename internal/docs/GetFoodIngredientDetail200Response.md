# GetFoodIngredientDetail200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**appraise** | **str** |  | [optional] 
**calory** | **str** | 每 100 克热量（大卡） | [optional] 
**calory_kj** | **str** | 每 100 克热量（千焦） | [optional] 
**carbohydrate** | **str** | 碳水化合物（克/100克） | [optional] 
**code** | **str** |  | [optional] 
**fat** | **str** | 脂肪（克/100克） | [optional] 
**fiber_dietary** | **str** | 膳食纤维（克/100克） | [optional] 
**gi** | **str** | 升糖指数 | [optional] 
**gl** | **str** | 血糖负荷 | [optional] 
**health_light** | **int** |  | [optional] 
**is_liquid** | **bool** |  | [optional] 
**large_image_url** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**natrium** | **str** | 钠含量（毫克/100克） | [optional] 
**protein** | **str** | 蛋白质（克/100克） | [optional] 
**thumb_image_url** | **str** |  | [optional] 
**units** | [**List[GetFoodIngredientDetail200ResponseUnitsInner]**](GetFoodIngredientDetail200ResponseUnitsInner.md) |  | [optional] 
**weight** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_food_ingredient_detail200_response import GetFoodIngredientDetail200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetFoodIngredientDetail200Response from a JSON string
get_food_ingredient_detail200_response_instance = GetFoodIngredientDetail200Response.from_json(json)
# print the JSON string representation of the object
print(GetFoodIngredientDetail200Response.to_json())

# convert the object into a dict
get_food_ingredient_detail200_response_dict = get_food_ingredient_detail200_response_instance.to_dict()
# create an instance of GetFoodIngredientDetail200Response from a dict
get_food_ingredient_detail200_response_from_dict = GetFoodIngredientDetail200Response.from_dict(get_food_ingredient_detail200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


