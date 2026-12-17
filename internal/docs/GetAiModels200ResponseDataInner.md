# GetAiModels200ResponseDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capabilities** | **List[str]** | 模型支持的进阶能力标签。 | [optional] 
**id** | **str** | 模型唯一标识符。 | [optional] 
**input_modalities** | **List[str]** | 支持的输入模态列表。 | [optional] 
**name** | **str** | 模型展示名称。 | [optional] 
**output_modalities** | **List[str]** | 支持的输出模态列表。 | [optional] 
**provider** | **str** | 所属厂商。 | [optional] 
**type** | **str** | 模型类型。 | [optional] 

## Example

```python
from uapi.models.get_ai_models200_response_data_inner import GetAiModels200ResponseDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of GetAiModels200ResponseDataInner from a JSON string
get_ai_models200_response_data_inner_instance = GetAiModels200ResponseDataInner.from_json(json)
# print the JSON string representation of the object
print(GetAiModels200ResponseDataInner.to_json())

# convert the object into a dict
get_ai_models200_response_data_inner_dict = get_ai_models200_response_data_inner_instance.to_dict()
# create an instance of GetAiModels200ResponseDataInner from a dict
get_ai_models200_response_data_inner_from_dict = GetAiModels200ResponseDataInner.from_dict(get_ai_models200_response_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


