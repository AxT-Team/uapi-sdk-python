# GetAiModels200ResponseMeta

列表分页与状态元数据。

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**generated_at** | **str** | 目录快照的生成时间。 | [optional] 
**has_more** | **bool** | 是否还有下一页。 | [optional] 
**limit** | **int** | 单次请求数量上限。 | [optional] 
**page** | **int** | 当前页码。 | [optional] 
**returned** | **int** | 本次实际返回的数量。 | [optional] 
**stale** | **bool** | 当前目录数据是否陈旧（长时间未更新）。 | [optional] 
**total** | **int** | 符合条件的总模型数。 | [optional] 

## Example

```python
from uapi.models.get_ai_models200_response_meta import GetAiModels200ResponseMeta

# TODO update the JSON string below
json = "{}"
# create an instance of GetAiModels200ResponseMeta from a JSON string
get_ai_models200_response_meta_instance = GetAiModels200ResponseMeta.from_json(json)
# print the JSON string representation of the object
print(GetAiModels200ResponseMeta.to_json())

# convert the object into a dict
get_ai_models200_response_meta_dict = get_ai_models200_response_meta_instance.to_dict()
# create an instance of GetAiModels200ResponseMeta from a dict
get_ai_models200_response_meta_from_dict = GetAiModels200ResponseMeta.from_dict(get_ai_models200_response_meta_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


