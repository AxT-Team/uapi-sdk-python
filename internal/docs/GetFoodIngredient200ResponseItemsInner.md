# GetFoodIngredient200ResponseItemsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calory** | **str** | 每 100 克热量（大卡） | [optional] 
**carbohydrate** | **float** | 每 100 克碳水化合物（克） | [optional] 
**code** | **str** | 食材编码，用于详情接口 | [optional] 
**health_light** | **int** | 1 绿灯 / 2 黄灯 / 3 红灯 | [optional] 
**name** | **str** |  | [optional] 
**thumb_image_url** | **str** |  | [optional] 
**weight** | **str** | 热量对应的克重基准 | [optional] 

## Example

```python
from uapi.models.get_food_ingredient200_response_items_inner import GetFoodIngredient200ResponseItemsInner

# TODO update the JSON string below
json = "{}"
# create an instance of GetFoodIngredient200ResponseItemsInner from a JSON string
get_food_ingredient200_response_items_inner_instance = GetFoodIngredient200ResponseItemsInner.from_json(json)
# print the JSON string representation of the object
print(GetFoodIngredient200ResponseItemsInner.to_json())

# convert the object into a dict
get_food_ingredient200_response_items_inner_dict = get_food_ingredient200_response_items_inner_instance.to_dict()
# create an instance of GetFoodIngredient200ResponseItemsInner from a dict
get_food_ingredient200_response_items_inner_from_dict = GetFoodIngredient200ResponseItemsInner.from_dict(get_food_ingredient200_response_items_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


