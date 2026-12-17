# GetAiModels200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[GetAiModels200ResponseDataInner]**](GetAiModels200ResponseDataInner.md) | 模型数据列表。 | [optional] 
**meta** | [**GetAiModels200ResponseMeta**](GetAiModels200ResponseMeta.md) |  | [optional] 

## Example

```python
from uapi.models.get_ai_models200_response import GetAiModels200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetAiModels200Response from a JSON string
get_ai_models200_response_instance = GetAiModels200Response.from_json(json)
# print the JSON string representation of the object
print(GetAiModels200Response.to_json())

# convert the object into a dict
get_ai_models200_response_dict = get_ai_models200_response_instance.to_dict()
# create an instance of GetAiModels200Response from a dict
get_ai_models200_response_from_dict = GetAiModels200Response.from_dict(get_ai_models200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


